## API

#### init_runner_base

* initialize the base content
* ```init.init_runner_base(some_logger, prefix)```
    * ```logger```: optional; set the logger instance;
      defaults to [FalconLogger](https://arrizza.com/python-falcon-logger.html)
    * ```prefix```: set the prefix to use for any logging

#### handle_unknown_arg

* callback when an unknown CLI arg is found by get_cli_info().
* ```def handle_unknown_arg(self, arg)```
    * arg - the CLI argument found
    * should return True if no error occurred, False when an error occurs

* Normally this is overridden when using this base class

    ```python
    def handle_unknown_arg(self, arg):
        if arg == 'special-arg':
            return True

        svc.log.warn(f'unknown arg: "{arg}"')
        return False
    ```

#### nothing_chosen

* returns True if the cmd list from the CLI is empty, False otherwise

#### report_err_msg

* reports the list of registered commands and their descriptions

#### get_cli_info

* get commands and args from the command line via sys.argv

#### sort_order (property and setter)

* set the order that the commands are executed
    * ```created``` - (default) run as created via calls to register()
    * ```entered``` - run as entered
    * ```alpha``` - sort alphabetically
    * ```index``` - sort by index (see the add_cmd ```sort_idx``` arg)

#### cmds

* returns the current set of commands that can be run

#### run_all

* run all of the commands requested by the CLI. The commands are sorted according to the sort_order()
* see run_cmd() for running individual commands.

#### run_cmd

* run the given command. Typically run via run_all().
* ```run_cmd(cmd_name)```
    * cmd_name - the cmd name
    * returns an integer rc

#### register mainline

* called by mainline apps with a list of task classes or a single task class
* These tasks are instatianted and then registered by calling the register callback
  in that class.

#### register callback

* callback in task classes called by runner_base
* ```def register(self, runner):```
    * ```runner``` - reference to the py_runner instance

* These are used to add commands and arguments for that task class
    * commands are added by ```add_cmd```
    * args are added by one of:
        * add_bool_arg
        * add_int_arg
        * add_str_arg
        * add_float_arg

#### add_cmd

* called by task classes to add a command to the current list
* ```self._runner.add_cmd(cmd, cmd_fn, desc, prereqs, sort_idx)```
    * ```cmd``` - the command name
    * ```cmd_fn``` - the function to invoke when this command is named
    * ```desc``` - help for this command
    * ```prereqs``` - any pre-requisite commands for this cmd
    * ```sort_idx``` - the sorting value/index for this cmd (see sort_order)

#### add_bool_arg

* used to define a boolean argument, typically done in the task class's register() callback

* ```self._runner.add_bool_arg(cmd, arg, default)```
    * ```cmd``` - the command this arg is used by
    * ```arg``` - the full argument
    * ```default``` - the default value to use; default is False
    * the arg is available in the run functions e.g

    ```python
    # in register()
    self._runner.add_bool_arg('task4', '--bool1')
    # ... skip ...

    # in run_fn()
    if self._runner.args.bool1:
        self.do_something()
    ```

    * note the name is trimmed similar to argparse:
      initial "--" are removed and embedded "-" are converted to "_"

#### add_int_arg

* used to define an integer argument, typically done in the task class's register() callback

* ```self._runner.add_int_arg(cmd, arg, default)```
    * ```cmd``` - the command this arg is used by
    * ```arg``` - the full argument
    * ```default``` - the default value to use; default is 0
    * the arg is available in the run functions e.g

    ```python
    # in register()
    self._runner.add_int_arg('task4', '--int1', default=42)
    # ... skip ...

    # in run_fn()
    print(f'the value is {self._runner.args.int1}')
    ```

    * note the name is trimmed similar to argparse:
      initial "--" are removed and embedded "-" are converted to "_"

#### add_float_arg

* used to define a float argument, typically done in the task class's register() callback

* ```self._runner.add_float_arg(cmd, arg, default)```
    * ```cmd``` - the command this arg is used by
    * ```arg``` - the full argument
    * ```default``` - the default value to use; default is 0.0
    * the arg is available in the run functions e.g

    ```python
    # in register()
    self._runner.add_float_arg('task4', '--float1', default=3.14)
    # ... skip ...

    # in run_fn()
    print(f'the value is {self._runner.args.float1}')
    ```

    * note the name is trimmed similar to argparse:
      initial "--" are removed and embedded "-" are converted to "_"

#### add_str_arg

* used to define a string argument, typically done in the task class's register() callback

* ```self._runner.add_float_arg(cmd, arg, default)```
    * ```cmd``` - the command this arg is used by
    * ```arg``` - the full argument
    * ```default``` - the default value to use; default is '' (empty string)
    * the arg is available in the run functions e.g

    ```python
    # in register()
    self._runner.add_str_arg('task4', '--str1', default='hello world')
    # ... skip ...

    # in run_fn()
    print(f'the value is {self._runner.args.str1}')
    ```

    * note the name is trimmed similar to argparse:
      initial "--" are removed and embedded "-" are converted to "_"

#### rc

* returns the current return code.
* Note the return code is a sum of all values returned by the invoked command functions

#### args

* returns references CLI args entered
* used to get the value for the current value for that arg e.g.

    ```python
    # in register()
    self._runner.add_int_arg('task4', '--int1', default=42)
    # ... skip...
    # in run()
    if self._runner.args.int1 > 40:
        self._do_something(self._runner.args.int1)
    ```

* Note: "-n" is predefined. This causes run_cmd() to only write a log line to stdout.

#### is_given

* ```self._runner.is_given('--int1')```
    * returns True if the ```--int1``` was used on the CLI, false otherwise

#### dry_run

* returns True if this a dry run. see "-n" CLI arg.

#### delete_cmd

* delete the given command from the list of commands to run
* ```delete_cmd(cmd_name)```
    * cmd_name - the cmd to remove
