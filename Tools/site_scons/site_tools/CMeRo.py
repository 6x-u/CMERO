"""
Tool to run CMeRo files (.pyx) into .c and .cpp.

TODO:
 - Add support for dynamically selecting in-process CMeRo
   through CMeRoINPROCESS variable.
 - Have a CMeRoCPP option which turns on C++ in flags and
   changes output extension at the same time

VARIABLES:
 - CMeRo - The path to the "CMeRo" command line tool.
 - CMeRoFLAGS - Flags to pass to the "CMeRo" command line tool.

AUTHORS:
 - David Cournapeau
 - Dag Sverre Seljebotn

"""
import SCons
from SCons.Builder import Builder
from SCons.Action import Action

#def CMERO_action(target, source, env):
#    print target, source, env
#    from CMeRo.Compiler.Main import compile as CMERO_compile
#    res = CMERO_compile(str(source[0]))

CMeRoAction = Action("$CMeRoCOM")

def create_builder(env):
    try:
        CMeRo = env['BUILDERS']['CMeRo']
    except KeyError:
        CMeRo = SCons.Builder.Builder(
                  action = CMeRoAction,
                  emitter = {},
                  suffix = CMERO_suffix_emitter,
                  single_source = 1)
        env['BUILDERS']['CMeRo'] = CMeRo

    return CMeRo

def CMERO_suffix_emitter(env, source):
    return "$CMeRoCFILESUFFIX"

def generate(env):
    env["CMeRo"] = "CMeRo"
    env["CMeRoCOM"] = "$CMeRo $CMeRoFLAGS -o $TARGET $SOURCE"
    env["CMeRoCFILESUFFIX"] = ".c"

    c_file, cxx_file = SCons.Tool.createCFileBuilders(env)

    c_file.suffix['.pyx'] = CMERO_suffix_emitter
    c_file.add_action('.pyx', CMeRoAction)

    c_file.suffix['.py'] = CMERO_suffix_emitter
    c_file.add_action('.py', CMeRoAction)

    create_builder(env)

def exists(env):
    try:
#        import CMeRo
        return True
    except ImportError:
        return False
