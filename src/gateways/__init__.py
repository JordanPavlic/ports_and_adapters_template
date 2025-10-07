"""Reusable infrastructure gateways independent from application ports.

This package provides concrete or abstract gateway utilities that ports/adapters can use.
"""

from .filesystem import FileSystemGateway, LocalFileSystemGateway
from .rest import RestGateway, RestResponse
from .sql import SQLGateway

__all__ = [
    "SQLGateway",
    "RestGateway",
    "RestResponse",
    "FileSystemGateway",
    "LocalFileSystemGateway",
]
