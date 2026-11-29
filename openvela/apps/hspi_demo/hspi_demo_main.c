/****************************************************************************
 * apps/examples/hspi_demo/hspi_demo_main.c
 *
 * Minimal Huangshan Pi NuttX demo:
 *   - one thread samples /dev/adc0 every 500 ms
 *   - one thread polls /dev/buttons
 *   - a printer task receives both through a POSIX message queue
 *
 * Usage:
 *   nsh> hspi_demo [seconds]
 *
 * Default run time is 30 seconds.  Ctrl-C is not handled specially; let the
 * time expire or reset the board.
 ****************************************************************************/

#include <nuttx/config.h>

#include <errno.h>
#include <fcntl.h>
#include <mqueue.h>
#include <poll.h>
#include <pthread.h>
#include <stdbool.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <sys/ioctl.h>
#include <time.h>
#include <unistd.h>

#include <nuttx/analog/adc.h>
#include <nuttx/analog/ioctl.h>
#include <nuttx/input/buttons.h>

#define HSPI_MQ_NAME       "/hspi_demo"
#define HSPI_MQ_MAXMSG     16
#define HSPI_ADC_INTERVAL  500000
#define HSPI_BTN_POLL_MS   200

/* Board GPIO helper (vendor/sifli/chips/sf32lb52/sifli_gpio.c).
 * PA43 is driver pin 43.
 */

extern bool sifli_gpio_read(uint32_t pin);

#define HSPI_KEY1_PIN 34
#define HSPI_KEY2_PIN 43

enum hspi_sample_type
{
  HSPI_SAMPLE_ADC = 1,
  HSPI_SAMPLE_BUTTON = 2,
  HSPI_SAMPLE_RAW = 3
};

struct hspi_sample_s
{
  int type;
  int channel;
  int32_t value;
  btn_buttonset_t buttons;
};

static mqd_t g_mq;
static volatile bool g_stop;

static void hspi_send(const struct hspi_sample_s *sample)
{
  if (mq_send(g_mq, (const char *)sample, sizeof(*sample), 0) < 0)
    {
      if (errno != EAGAIN)
        {
          printf("hspi_demo: mq_send failed: %d\n", errno);
        }
    }
}

static void *hspi_adc_thread(void *arg)
{
  struct adc_msg_s samples[8];
  struct hspi_sample_s out;
  int fd;

  (void)arg;

  fd = open("/dev/adc0", O_RDONLY);
  if (fd < 0)
    {
      printf("hspi_demo: open /dev/adc0 failed: %d\n", errno);
      return NULL;
    }

  while (!g_stop)
    {
      ssize_t nread;
      int i;
      int count;

      if (ioctl(fd, ANIOC_TRIGGER, 0) < 0 && errno != ENOTTY)
        {
          printf("hspi_demo: ADC trigger failed: %d\n", errno);
        }

      nread = read(fd, samples, sizeof(samples));
      if (nread > 0)
        {
          count = nread / sizeof(samples[0]);
          for (i = 0; i < count; i++)
            {
              out.type = HSPI_SAMPLE_ADC;
              out.channel = samples[i].am_channel;
              out.value = samples[i].am_data;
              out.buttons = 0;
              hspi_send(&out);
            }
        }
      else if (nread < 0 && errno != EINTR)
        {
          printf("hspi_demo: ADC read failed: %d\n", errno);
        }

      usleep(HSPI_ADC_INTERVAL);
    }

  close(fd);
  return NULL;
}

static void *hspi_button_thread(void *arg)
{
  struct hspi_sample_s out;
  struct pollfd pfd;
  btn_buttonset_t supported = 0;
  btn_buttonset_t last = 0;
  bool raw1_last;
  bool raw2_last;
  int fd;

  (void)arg;

  fd = open("/dev/buttons", O_RDONLY);
  if (fd < 0)
    {
      printf("hspi_demo: open /dev/buttons failed: %d\n", errno);
      return NULL;
    }

  if (ioctl(fd, BTNIOC_SUPPORTED, &supported) < 0)
    {
      printf("hspi_demo: BTNIOC_SUPPORTED failed: %d\n", errno);
    }

  if (read(fd, &last, sizeof(last)) != sizeof(last))
    {
      last = 0;
    }

  out.type = HSPI_SAMPLE_BUTTON;
  out.channel = 0;
  out.value = 0;
  out.buttons = last;
  hspi_send(&out);

  raw1_last = sifli_gpio_read(HSPI_KEY1_PIN);
  raw2_last = sifli_gpio_read(HSPI_KEY2_PIN);

  out.type = HSPI_SAMPLE_RAW;
  out.channel = HSPI_KEY1_PIN;
  out.value = raw1_last;
  hspi_send(&out);
  out.channel = HSPI_KEY2_PIN;
  out.value = raw2_last;
  hspi_send(&out);

  pfd.fd = fd;
  pfd.events = POLLIN;

  while (!g_stop)
    {
      bool raw1;
      bool raw2;
      int ret;

      pfd.revents = 0;
      ret = poll(&pfd, 1, HSPI_BTN_POLL_MS);
      if (ret < 0)
        {
          if (errno != EINTR)
            {
              printf("hspi_demo: button poll failed: %d\n", errno);
              break;
            }
        }
      else if (ret > 0 && (pfd.revents & POLLIN) != 0)
        {
          btn_buttonset_t state;

          if (read(fd, &state, sizeof(state)) == sizeof(state) &&
              state != last)
            {
              last = state;
              out.type = HSPI_SAMPLE_BUTTON;
              out.buttons = state;
              hspi_send(&out);
            }
        }

      /* Read PA34/PA43 directly.  This separates a GPIO/VBAT problem from
       * a buttons-driver problem: the raw level should change even if the
       * upper-half driver never reports an event.  PA34 is KEY1/PWRKEY and
       * is not registered with /dev/buttons.
       */

      raw1 = sifli_gpio_read(HSPI_KEY1_PIN);
      if (raw1 != raw1_last)
        {
          raw1_last = raw1;
          out.type = HSPI_SAMPLE_RAW;
          out.channel = HSPI_KEY1_PIN;
          out.value = raw1;
          hspi_send(&out);
        }

      raw2 = sifli_gpio_read(HSPI_KEY2_PIN);
      if (raw2 != raw2_last)
        {
          raw2_last = raw2;
          out.type = HSPI_SAMPLE_RAW;
          out.channel = HSPI_KEY2_PIN;
          out.value = raw2;
          hspi_send(&out);
        }
    }

  close(fd);
  return NULL;
}

int main(int argc, FAR char *argv[])
{
  struct mq_attr attr;
  pthread_t adc_thread;
  pthread_t button_thread;
  int seconds = 30;
  time_t start;

  if (argc > 1)
    {
      seconds = atoi(argv[1]);
      if (seconds <= 0)
        {
          seconds = 30;
        }
    }

  memset(&attr, 0, sizeof(attr));
  attr.mq_maxmsg = HSPI_MQ_MAXMSG;
  attr.mq_msgsize = sizeof(struct hspi_sample_s);

  mq_unlink(HSPI_MQ_NAME);
  g_mq = mq_open(HSPI_MQ_NAME, O_RDWR | O_CREAT | O_NONBLOCK,
                 0666, &attr);
  if (g_mq == (mqd_t)-1)
    {
      printf("hspi_demo: mq_open failed: %d\n", errno);
      return 1;
    }

  printf("hspi_demo: start, %d seconds\n", seconds);

  if (pthread_create(&adc_thread, NULL, hspi_adc_thread, NULL) != 0)
    {
      printf("hspi_demo: create ADC thread failed\n");
      mq_close(g_mq);
      mq_unlink(HSPI_MQ_NAME);
      return 1;
    }

  if (pthread_create(&button_thread, NULL, hspi_button_thread, NULL) != 0)
    {
      printf("hspi_demo: create button thread failed\n");
      g_stop = true;
      pthread_join(adc_thread, NULL);
      mq_close(g_mq);
      mq_unlink(HSPI_MQ_NAME);
      return 1;
    }

  start = time(NULL);
  while (time(NULL) - start < seconds)
    {
      struct hspi_sample_s sample;
      ssize_t nread;

      nread = mq_receive(g_mq, (char *)&sample, sizeof(sample), NULL);
      if (nread == sizeof(sample))
        {
          if (sample.type == HSPI_SAMPLE_ADC)
            {
              printf("[adc] channel=%d value=%ld\n",
                     sample.channel, (long)sample.value);
            }
          else if (sample.type == HSPI_SAMPLE_BUTTON)
            {
              printf("[btn] state=0x%08lx\n",
                     (unsigned long)sample.buttons);
            }
          else if (sample.type == HSPI_SAMPLE_RAW)
            {
              printf("[raw] PA%d=%ld\n", sample.channel,
                     (long)sample.value);
            }
        }
      else if (nread < 0 && errno != EAGAIN)
        {
          printf("hspi_demo: mq_receive failed: %d\n", errno);
        }

      usleep(100000);
    }

  g_stop = true;
  pthread_join(adc_thread, NULL);
  pthread_join(button_thread, NULL);
  mq_close(g_mq);
  mq_unlink(HSPI_MQ_NAME);

  printf("hspi_demo: done\n");
  return 0;
}
