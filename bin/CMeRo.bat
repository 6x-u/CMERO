@REM Start CMeRo from windows commandline as "CMeRo", not "CMeRo.py".
@REM This is especially useful for windows power shell, as no extra window
@REM is used.

@echo OFF
python -c "from CMeRo.Compiler.Main import main; main(command_line = 1)" %*
