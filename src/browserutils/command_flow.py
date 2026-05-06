

from collections.abc import Callable
import shlex


def register_command(commands: dict[str, Callable], command_str: str | None = None):
    """
    Registers a command in a command dictionary.
    """

    def decorator(func: Callable):
        name = func.__name__ if command_str is None else command_str
        commands[name] = func
        return func

    return decorator

class MetaInteractor(type):

    '''
    The meta class of interactor

    Guarantees every interactor has classes defined and inherits the parents commands

    '''

    def __init__(self, name, bases, dict, /, **kwds):
        super().__init__(name, bases, dict, **kwds)

        bases_commands = {}
        for base in bases:

            if issubclass(base, Interactor):
                bases_commands = {**base.commands}

        self.commands = {
            **bases_commands,
            **self.commands
        }


    @classmethod
    def __prepare__(metacls, name, bases, /, **kwds):
        
        return {
            **super().__prepare__(name, bases, **kwds),
            "commands" : {}
        }
    


class Interactor(metaclass=MetaInteractor):

    '''
    Represents the context of interacting with an entity (such as a browser), with commands associated with it
    '''

    commands : dict[str, Callable] = {} # list of commands in the form of "name" -> fun

    def __init__(self):
        self.name = str(type(self))
        pass

    def run_command_loop(self):
        run_command_loop(self)

    


def run_command_loop(interactor : Interactor):

    '''
    Executes the loop of querying and processing commands for an interactor
    '''

    over = False
    while not over:
        over = interpret_and_run_command(interactor)


def interpret_command(input_text):

    input_text = input_text.strip()
    parts = shlex.split(input_text) # this retains things like whole strings inside quotes

    command_name = parts[0]
    args: list[str] = []
    kwargs: dict[str, str] = {}

    for part in parts[1:]:
        if "=" in part:
            key, value = part.split("=", 1)
            kwargs[key] = value

        else:
            args.append(part)

    return command_name, args, kwargs


def interpret_and_run_command(interactor : Interactor):

    '''
    Interprets input of user and runs the command, given the interactor
    '''

    input_text = input("Write here your command (type 'help' for list of commands)\nType 'exit' to exit\n\n>")
    
    command_name, args, kwargs = interpret_command(input_text)
    command_name = command_name.lower()

    match command_name:

        case "help":
            __help(interactor)

        case "exit":
            return True

        case _:

            commands = type(interactor).commands

            command_fun : Callable = commands.get(command_name)

            if command_fun is None:
                print(f"'{input_text}' is not a valid command")

            else:
                #try:
                    command_fun(interactor, *args, **kwargs)

                #except Exception as e:
                #    print(f"Exception when running command '{input_text}': {e}")

    print("\n")

    return False


def __help(interactor : Interactor):

    '''
    Prints information for the commands of a given interactor
    '''

    commands = type(interactor).commands

    print(f"<name of function>: <description>")
    for name, function in commands.items():
        print(f"{name}: {function.__doc__}")