import itertools
import time
from threading import Thread, Event

def spin(msg: str, done: Event) -> None:
    """Display a spinning cursor with a message until done is set."""
    for char in itertools.cycle(r'\|/-'):
        status = f'\r{char} {msg}'
        print(status, flush=True, end='')
        if done.is_set():
            break

    blanks = ' ' * len(status)
    print(f'\r{blanks}\r', end='')

def slow() -> int:
    """Simulate a slow computation."""
    time.sleep(3)
    return 42

def supervisor() -> int:
    """Run the spinner in a separate thread while performing a slow computation."""
    done = Event()
    spinner = Thread(target=spin, args=('thinking!', done))
    print(f'spinner object: {spinner}')
    spinner.start()

    result = slow()
    done.set()
    spinner.join()
    return result

def main() -> None:
    result = supervisor()
    print(f'Answer: {result}')

if __name__ == '__main__':
    main()