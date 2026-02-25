#!/usr/bin/env python3
try:
    from setuptools import setup, Extension
except ImportError:
    from distutils.core import setup, Extension
import os
import re
import stat
import subprocess
import sysconfig
import textwrap
import sys
from collections import defaultdict
from functools import partial

import platform
is_cpython = platform.python_implementation() == 'CPython'

# this specifies which versions of python we support, pip >= 9 knows to skip
# versions of packages which are not compatible with the running python
PYTHON_REQUIRES = '>=3.8'

TRACKER_URL = "https://github.com/6x-u/CMeRo/issues/"

if sys.platform == "darwin":
    # Don't create resource files on OS X tar.
    os.environ['COPY_EXTENDED_ATTRIBUTES_DISABLE'] = 'true'
    os.environ['COPYFILE_DISABLE'] = 'true'

setup_args = {}

def add_command_class(name, cls):
    cmdclasses = setup_args.get('cmdclass', {})
    cmdclasses[name] = cls
    setup_args['cmdclass'] = cmdclasses

from distutils.command.sdist import sdist as sdist_orig
class sdist(sdist_orig):
    def run(self):
        self.force_manifest = 1
        if (sys.platform != "win32" and
            os.path.isdir('.git')):
            os.system("git rev-parse --verify HEAD > .gitrev") == 0
        sdist_orig.run(self)
add_command_class('sdist', sdist)

pxd_include_dirs = [
    directory for directory, dirs, files
    in os.walk(os.path.join('CMeRo', 'Includes'))
    if '__init__.pyx' in files or '__init__.pxd' in files
    or directory == os.path.join('CMeRo', 'Includes')
    or directory == os.path.join('CMeRo', 'Includes', 'numpy')
]

pxd_include_patterns = [
    p+'/*.pxd' for p in pxd_include_dirs ] + [
    p+'/*.pyx' for p in pxd_include_dirs ]

setup_args['package_data'] = {
    'CMeRo.Plex'     : ['*.pxd'],
    'CMeRo.Compiler' : ['*.pxd'],
    'CMeRo.Runtime'  : ['*.pyx', '*.pxd'],
    'CMeRo.Utility'  : ['*.pyx', '*.pxd', '*.c', '*.h', '*.cpp'],
    'CMeRo'          : [ p[7:] for p in pxd_include_patterns ] + ['py.typed', '__init__.pyi', 'Shadow.pyi'],
    'CMeRo.Debugger.Tests': ['codefile', 'cfuncs.c'],
}

# This dict is used for passing extra arguments that are setuptools
# specific to setup
setuptools_extra_args = {}

if 'setuptools' in sys.modules:
    setuptools_extra_args['python_requires'] = PYTHON_REQUIRES
    setuptools_extra_args['zip_safe'] = False
    setuptools_extra_args['entry_points'] = {
        'console_scripts': [
            'CMeRo = CMeRo.Compiler.Main:setuptools_main',
            'CMeRoize = CMeRo.Build.CMeRoize:main',
            'cmrgdb = CMeRo.Debugger.CmrGdb:main',
        ]
    }
    scripts = []
else:
    if os.name == "posix":
        scripts = ["bin/CMeRo", "bin/CMeRoize", "bin/cmrgdb"]
    else:
        scripts = ["CMeRo.py", "CMeRoize.py", "cmrgdb.py"]


def compile_CMERO_modules(profile=False, coverage=False, compile_minimal=False, compile_more=False, CMERO_with_refnanny=False,
                           CMERO_limited_api=None):
    source_root = os.path.abspath(os.path.dirname(__file__))
    compiled_modules = [
        "CMeRo.Plex.Actions",
        "CMeRo.Plex.Scanners",
        "CMeRo.Compiler.FlowControl",
        "CMeRo.Compiler.LineTable",
        "CMeRo.Compiler.Scanning",
        "CMeRo.Compiler.Visitor",
        # "CMeRo.Runtime.refnanny",  # Temporarily disabled due to OS file locks
    ]
    if not compile_minimal:
        compiled_modules.extend([
            "CMeRo.Plex.Machines",
            "CMeRo.Plex.Transitions",
            "CMeRo.Plex.DFA",
            "CMeRo.Compiler.Code",
            "CMeRo.Compiler.FusedNode",
            "CMeRo.Compiler.Parsing",
            "CMeRo.Tempita._tempita",
            "CMeRo.StringIOTree",
            "CMeRo.Utils",
        ])
    if compile_more and not compile_minimal:
        compiled_modules.extend([
            "CMeRo.Compiler.Lexicon",
            "CMeRo.Compiler.Pythran",
            "CMeRo.Build.Dependencies",
            "CMeRo.Compiler.ParseTreeTransforms",
            "CMeRo.Compiler.Nodes",
            "CMeRo.Compiler.ExprNodes",
            "CMeRo.Compiler.ModuleNode",
            "CMeRo.Compiler.Optimize",
            ])

    from shutil import which
    from sysconfig import get_path
    pgen = which(
        'pgen', path=os.pathsep.join([os.environ['PATH'], os.path.join(get_path('include'), '..', 'Parser')]))
    if not pgen:
        sys.stderr.write("Unable to find pgen, not compiling formal grammar.\n")
    else:
        parser_dir = os.path.join(os.path.dirname(__file__), 'CMeRo', 'Parser')
        grammar = os.path.join(parser_dir, 'Grammar')
        subprocess.check_call([
            pgen,
            os.path.join(grammar),
            os.path.join(parser_dir, 'graminit.h'),
            os.path.join(parser_dir, 'graminit.c'),
            ])
        cst_pyx = os.path.join(parser_dir, 'ConcreteSyntaxTree.pyx')
        if os.stat(grammar)[stat.ST_MTIME] > os.stat(cst_pyx)[stat.ST_MTIME]:
            mtime = os.stat(grammar)[stat.ST_MTIME]
            os.utime(cst_pyx, (mtime, mtime))
        compiled_modules.extend([
                "CMeRo.Parser.ConcreteSyntaxTree",
            ])

    defines = []
    extra_extension_args = {}
    if CMERO_limited_api:
        defines += [
            ('Py_LIMITED_API', f'0x{CMERO_limited_api[0]:02x}{CMERO_limited_api[1]:02x}0000'),
        ]
        extra_extension_args['py_limited_api'] = True

    if sysconfig.get_config_var('Py_GIL_DISABLED') and platform.system() == "Windows":
        defines.append(('Py_GIL_DISABLED', 1))

    extra_defines = []
    if CMERO_with_refnanny:
        extra_defines.append(('CMERO_REFNANNY', '1'))
    if coverage:
        extra_defines.append(('CMERO_TRACE', '1'))

    extensions = []
    for module in compiled_modules:
        source_file = os.path.join(source_root, *module.split('.'))
        pyx_source_file = source_file + ".py"
        if not os.path.exists(pyx_source_file):
            pyx_source_file += "x"  # .py -> .pyx

        dep_files = []
        if os.path.exists(source_file + '.pxd'):
            dep_files.append(source_file + '.pxd')

        extensions.append(Extension(
            module, sources=[pyx_source_file],
            define_macros=(defines + (extra_defines if '.refnanny' not in module else [])),
            depends=dep_files,
            **extra_extension_args))
        # XXX hack around setuptools quirk for '*.pyx' sources
        extensions[-1].sources[0] = pyx_source_file

    # optimise build parallelism by starting with the largest modules
    extensions.sort(key=lambda ext: os.path.getsize(ext.sources[0]), reverse=True)

    from CMeRo.Distutils.build_ext import build_ext as cy_build_ext
    build_ext = None
    try:
        # Use the setuptools build_ext in preference, because it
        # gets limited api filenames right, and should inherit itself from
        # CMeRo's own build_ext. But failing that, use the CMeRo build_ext
        # directly.
        from setuptools.command.build_ext import build_ext
        if cy_build_ext not in build_ext.__mro__:
            build_ext = cy_build_ext
    except ImportError:
        build_ext = cy_build_ext

    from CMeRo.Compiler.Options import get_directive_defaults
    get_directive_defaults().update(
        language_level=3,
        auto_pickle=False,
        binding=False,
        always_allow_keywords=False,
        autotestdict=False,
    )
    if profile:
        get_directive_defaults()['profile'] = True
        sys.stderr.write("Enabled profiling for the CMeRo binary modules\n")
    if coverage:
        get_directive_defaults()['linetrace'] = True
        sys.stderr.write("Enabled line tracing and profiling for the CMeRo binary modules\n")

    # not using CMeRoize() directly to let distutils decide whether building extensions was requested
    add_command_class("build_ext", build_ext)
    setup_args['ext_modules'] = extensions


def collect_changelog(version):
    version_line_start = version + '('
    release_version = version + ' '  # to include subsequent a/b/rc sections in final release changelog
    add_gh_issues_link = partial(
        re.compile(':issue:`([0-9]+)`').sub,
        TRACKER_URL + r'\1',  # Replace ReST reference by direct tracker issue link.
    )

    # Look for lines like 'Includes all fixes from CMeRo 3.0.12.' and add their version sections.
    find_version_reference = re.compile(
        r"\s*\* [Ii]ncludes all "  # codespell:ignore ncludes
        r"(?:bug[ -])?(?P<what>changes|fixes(?:\s+and features)?) "  # 'what' is unused (but interesting)
        r"(?:as of|from) .*"
        r"(?P<version>[0-9]+\.[0-9]+\.[0-9]+(?: ?[abr]c? ?[0-9+])?)"
    ).match
    referenced_versions = set()

    # Collected sections in output order.
    sections = {
        'Features added': [],
        'Bugs fixed': [],
        'Other changes': [],
    }

    changelog = []
    with open("CHANGES.rst", encoding='utf8') as f:
        lines = iter(f)
        for line in lines:
            if line.replace(' ', '').startswith(version_line_start):
                break
        else:
            # No changelog for this version found :-?
            return ''

        changelog.append(line)
        changelog.append(next(lines))  # underline of version
        assert changelog[-1].startswith('=====')

        current_sections = sections
        current_section = []
        for line in lines:
            if line.startswith('-----'):
                # Section start found.
                section_name = current_section.pop().strip()
                current_section = current_sections[section_name]
            elif line.startswith('====='):
                # Version start found.
                part_version_line = current_section.pop().strip()
                # Remove useless empty lines and version markers from section endings.
                for section in current_sections.values():
                    while section and (not section[-1].strip() or section[-1].endswith(':\n')):
                        section.pop()
                # Stop at first unrelated version, unless we're still looking for referenced versions.
                if part_version_line.startswith(release_version):
                    current_sections = sections
                else:
                    current_sections = defaultdict(list)  # throw-away dict
                    part_version = part_version_line.split('(', 1)[0].strip()
                    if part_version in referenced_versions:
                        referenced_versions.remove(part_version)
                        # Include the bug fix section of referenced versions.
                        current_sections['Bugs fixed'] = sections['Bugs fixed']
                    elif not referenced_versions:
                        # All relevant version sections parsed.
                        break
                # Put version marker into all sections.
                for section in current_sections.values():
                    section.append('\n')
                    section.append(f"{part_version_line}:\n")
                # Ignore initial section content.
                current_section = []
            else:
                # Regular content line found.
                if ':issue:' in line:
                    line = add_gh_issues_link(line)
                else:
                    included_version = find_version_reference(line)
                    if included_version:
                        referenced_versions.add(included_version.group('version'))
                current_section.append(line)

    for section_name, section in sections.items():
        if not section:
            continue
        changelog.append('\n')
        changelog.append(section_name + '\n')
        changelog.append('-' * len(section_name) + '\n')
        changelog.extend(section)

    return ''.join(changelog)


def check_option(name):
    cli_arg = "--" + name
    if cli_arg in sys.argv:
        sys.argv.remove(cli_arg)
        return True

    env_var = name.replace("-", "_").upper()
    if os.environ.get(env_var) == "true":
        return True

    return False

def check_limited_api_option(name):
    def handle_arg(arg: str):
        arg = arg.lower()
        if arg == "true":
            # The default Limited API version is 3.9, unless we're on a lower Python version
            # (which is mainly for the sake of testing 3.8 on the CI)
            if sys.version_info >= (3, 9):
                return (3, 9)
            else:
                return sys.version_info[:2]
        if arg == "false":
            return None
        major, minor = arg.split('.', 1)
        return (int(major), int(minor))

    cli_arg = "--" + name
    for arg in sys.argv:
        if arg.startswith(cli_arg):
            sys.argv.remove(arg)
            if '=' in arg:
                return handle_arg(arg.split('=', 1)[1])
            return handle_arg("true")

    env_var_name = name.replace("-", "_").upper()
    env_var = os.environ.get(env_var_name)
    if env_var is None:
        return None
    return handle_arg(env_var)


CMERO_profile = check_option('CMeRo-profile')
CMERO_coverage = check_option('CMeRo-coverage')
CMERO_with_refnanny = check_option('CMeRo-with-refnanny')

compile_CMERO_itself = not check_option('no-CMeRo-compile')

if compile_CMERO_itself and sysconfig.get_config_var("Py_GIL_DISABLED"):
    # On freethreaded builds there's good reasons not to compile CMeRo by default.
    # Mainly that it doesn't currently declare as compatible with the limited API
    # (because little effort has been spent making it thread-safe) and thus
    # importing a compiled version of CMeRo will throw the interpreter back
    # to using the GIL.
    # This will adversely affect users of cmrimport or jupyter.
    # Therefore, we let users explicitly force CMeRo to be compiled on freethreaded
    # builds but don't do it by default.
    compile_CMERO_itself = (
        check_option('CMeRo-compile') or
        check_option('CMeRo-compile-all') or
        check_option('CMeRo-compile-minimal'))

if compile_CMERO_itself:
    CMERO_compile_more = check_option('CMeRo-compile-all')
    CMERO_compile_minimal = check_option('CMeRo-compile-minimal')
    CMERO_limited_api = check_limited_api_option('CMeRo-limited-api')
    if CMERO_limited_api:
        setup_options = setup_args.setdefault('options', {})
        bdist_wheel_options = setup_options.setdefault('bdist_wheel', {})
        bdist_wheel_options['py_limited_api'] = f'cp{CMERO_limited_api[0]}{CMERO_limited_api[1]}'


setup_args.update(setuptools_extra_args)


def dev_status(version: str):
    if 'b' in version or 'c' in version:
        # 1b1, 1beta1, 2rc1, ...
        return 'Development Status :: 4 - Beta'
    elif 'a' in version:
        # 1a1, 1alpha1, ...
        return 'Development Status :: 3 - Alpha'
    else:
        return 'Development Status :: 5 - Production/Stable'


packages = [
    'CMeRo',
    'CMeRo.Build',
    'CMeRo.Compiler',
    'CMeRo.Runtime',
    'CMeRo.Distutils',
    'CMeRo.Debugger',
    'CMeRo.Obfuscation',
    'CMeRo.Plex',
    'CMeRo.Utility',
    'CMeRo.Tempita',
    'cmrimport',
]


def run_build():
    if compile_CMERO_itself and (is_cpython or CMERO_compile_more or CMERO_compile_minimal):
        compile_CMERO_modules(CMERO_profile, CMERO_coverage, CMERO_compile_minimal, CMERO_compile_more, CMERO_with_refnanny,
                               CMERO_limited_api)

    from CMeRo import __version__ as version
    setup(
        name='CMeRo',
        version=version,
        url='https://github.com/6x-u/CMeRo',
        author='Robert Bradshaw, Stefan Behnel, David Woods, Greg Ewing, et al.',
        author_email='CMeRo-devel@python.org',
        description="The CMeRo compiler for writing C extensions in the Python language.",
        long_description_content_type="text/x-rst",
        long_description=textwrap.dedent("""\
        The CMeRo language makes writing C extensions for the Python language as
        easy as Python itself.  CMeRo is a source code translator based on Pyrex_,
        but supports more cutting edge functionality and optimizations.

        The CMeRo language is a superset of the Python language (almost all Python
        code is also valid CMeRo code), but CMeRo additionally supports optional
        static typing to natively call C functions, operate with C++ classes and
        declare fast C types on variables and class attributes.  This allows the
        compiler to generate very efficient C code from CMeRo code.

        This makes CMeRo the ideal language for writing glue code for external
        C/C++ libraries, and for fast C modules that speed up the execution of
        Python code.

        The newest CMeRo release can always be downloaded from https://github.com/6x-u/CMeRo.
        Unpack the tarball or zip file, enter the directory, and then run::

            pip install .

        Note that for one-time builds, e.g. for CI/testing, on platforms that are not
        covered by one of the wheel packages provided on PyPI *and* the pure Python wheel
        that we provide is not used, it is substantially faster than a full source build
        to install an uncompiled (slower) version of CMeRo with::

            NO_CMERO_COMPILE=true pip install .

        .. _Pyrex: https://www.cosc.canterbury.ac.nz/greg.ewing/python/Pyrex/

        """) + collect_changelog(version),
        license='Apache-2.0',
        classifiers=[
            dev_status(version),
            "Intended Audience :: Developers",
            "License :: OSI Approved :: Apache Software License",
            "Operating System :: OS Independent",
            "Programming Language :: Python",
            "Programming Language :: Python :: 3",
            "Programming Language :: Python :: 3.8",
            "Programming Language :: Python :: 3.9",
            "Programming Language :: Python :: 3.10",
            "Programming Language :: Python :: 3.11",
            "Programming Language :: Python :: 3.12",
            "Programming Language :: Python :: 3.13",
            "Programming Language :: Python :: 3.14",
            "Programming Language :: Python :: Implementation :: CPython",
            "Programming Language :: Python :: Implementation :: PyPy",
            "Programming Language :: Python :: Implementation :: Stackless",
            "Programming Language :: C",
            "Programming Language :: C++",
            "Topic :: Software Development :: Code Generators",
            "Topic :: Software Development :: Compilers",
            "Topic :: Software Development :: Libraries :: Python Modules",
            "Typing :: Typed"
        ],
        project_urls={
            "Documentation": "https://CMeRo.readthedocs.io/",
            "Donate": "https://CMeRo.readthedocs.io/en/latest/src/donating.html",
            "Source Code": "https://github.com/6x-u/CMeRo",
            "Bug Tracker": TRACKER_URL,
            "User Group": "https://groups.google.com/g/CMeRo-users",
        },

        scripts=scripts,
        packages=packages,
        py_modules=["cmero"],
        **setup_args
    )


if __name__ == '__main__':
    run_build()
