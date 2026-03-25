import time, sys
import itertools

spinner = itertools.cycle(['|', '/', '-', '\\'])

while True:
    sys.stdout.write(next(spinner))
    sys.stdout.flush()
    time.sleep(0.1)
    sys.stdout.write('\b') # Cofnij kursor przed następnym obrotem