"""
Check that the version compiled into the C extension matches the installed
package metadata, which comes from pyproject.toml. Release 2.3.0 shipped
reporting k_ctds.__version__ == '2.2.0' because the two were maintained
separately; setup.py now derives one from the other, and this test keeps
them from drifting apart again.

No database connection required.
"""
import unittest

try:
    from importlib.metadata import version as _dist_version
except ImportError:  # pragma: nocover
    _dist_version = None

import k_ctds


class TestVersion(unittest.TestCase):

    def test_version_info_shape(self):
        self.assertEqual(len(k_ctds.version_info), 3)
        self.assertTrue(all(isinstance(part, int) for part in k_ctds.version_info))
        self.assertEqual(k_ctds.__version__,
                         '.'.join(str(part) for part in k_ctds.version_info))

    @unittest.skipIf(_dist_version is None, 'importlib.metadata unavailable')
    def test_matches_package_metadata(self):
        try:
            dist_version = _dist_version('k-ctds')
        except Exception as ex:  # noqa: BLE001  # pragma: nocover
            self.skipTest('k-ctds is not installed as a distribution: {}'.format(ex))
        self.assertEqual(k_ctds.__version__, dist_version)
