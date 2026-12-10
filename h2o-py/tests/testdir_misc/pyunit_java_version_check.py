import sys
sys.path.insert(1, "../../")

from h2o.backend.server import H2OLocalServer
from h2o.exceptions import H2OStartupError


def test_java_version_check():
    H2OLocalServer._has_compatible_version('java version "1.8.0_402"')
    H2OLocalServer._has_compatible_version(
        '/usr/bin/java: libjli.so: no version information available\n'
        'openjdk version "17.0.21.1" 2026-11-17 LTS\n'
        'OpenJDK Runtime Environment Corretto-17.0.21.1.2 (build 17.0.21.1+2-LTS)\n'
        'OpenJDK 64-Bit Server VM Corretto-17.0.21.1.2 (build 17.0.21.1+2-LTS, mixed mode)\n'
    )

    for runtime in ("java", "openjdk"):
        banner = '{} version "1.7.0_80"'.format(runtime)
        try:
            H2OLocalServer._has_compatible_version(banner)
        except H2OStartupError as error:
            assert banner in str(error)
        else:
            raise AssertionError("Java 7 must be rejected: " + banner)


if __name__ == "__main__":
    test_java_version_check()
