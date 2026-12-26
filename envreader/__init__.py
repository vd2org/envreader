# Copyright (C) 2020-2026 by Vd.
# This file is part of EnvReader, the modern environment variables processor.
# EnvReader is released under the MIT License (see LICENSE-MIT) or Apache 2.0 (see LICENSE-APACHE) at your option.


from importlib import metadata

from .env_reader import EnvReader
from .exceptions import EnvMissingError, EnvTransformError
from .field import Field

__all__ = ('VERSION', 'EnvMissingError', 'EnvReader', 'EnvTransformError', 'Field', '__version__', 'version')


try:
    VERSION = metadata.version(__name__)
except metadata.PackageNotFoundError:
    VERSION = "0+unknown"

__version__ = VERSION


def version():
    return VERSION
