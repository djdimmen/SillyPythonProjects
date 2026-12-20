"""Digital Clock, by Al Sweigart al@inventwithpython.com
Displays a digital clock of the current time with a seven-segment
display. Press Ctrl-C to stop.
More info at https://en.wikipedia.org/wiki/Seven-segment_display
Requires sevseg.py to be in the same folder.
View this code at https://nostarch.com/big-book-small-python-projects
Tags: tiny, artistic"""

import sys, time
import sevseg  # Imports our sevseg.py program.

try:
    while True:  # Main program loop.
        # Clear the screen by printing several newlines:
        print('\n' * 60)

        # Get the current time from the computer's clock:
        current_time = time.localtime()
        hours = str(current_time.tm_hour % 12 or 12)
        minutes = str(current_time.tm_min).zfill(2)
        seconds = str(current_time.tm_sec).zfill(2)
        h_digits = sevseg.getSevSegStr(hours, 2).splitlines()
        m_digits = sevseg.getSevSegStr(minutes, 2).splitlines()
        s_digits = sevseg.getSevSegStr(seconds, 2).splitlines()
        for row in range(3):
            print(f"{h_digits[row]}  *  {m_digits[row]}  *  {s_digits[row]}")
        print()
        print('Press Ctrl-C to quit.')
        time.sleep(1)
except KeyboardInterrupt:
    print('Digital Clock, by Al Sweigart al@inventwithpython.com')
    sys.exit()