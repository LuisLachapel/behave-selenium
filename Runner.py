from behave.__main__ import main as behave_main
import sys

def run_behave_tests(tags=None):
    command = ['--no-capture', '--no-skipped']
    if tags:
        command.extend(['--tags',tags])
    sys.exit(behave_main(command))

if __name__ == '__main__':
    run_behave_tests(tags='@google_form_test2')