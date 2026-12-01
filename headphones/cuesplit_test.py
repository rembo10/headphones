import glob
import os
import shutil
import tempfile

from .unittestcompat import TestCase
from headphones.cuesplit import Directory


class DirectoryTest(TestCase):

    def setUp(self):
        self.path = tempfile.mkdtemp()
        self.addCleanup(shutil.rmtree, self.path)
        for name in ('notes.txt', '.hidden'):
            with open(os.path.join(self.path, name), 'w') as f:
                f.write('x')

    def test_lists_directory_without_glob1(self):
        """cuesplit: Directory does not need glob.glob1 (removed in Python 3.15)"""
        saved = getattr(glob, 'glob1', None)
        if saved is not None:
            del glob.glob1
        try:
            directory = Directory(self.path)
        finally:
            if saved is not None:
                glob.glob1 = saved
        self.assertEqual([c.name for c in directory.content], ['notes.txt'])
