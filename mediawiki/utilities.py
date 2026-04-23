"""
Utility functions
"""
import functools
import inspect
import sys
import time
from typing import Any, Callable, Dict, Optional


def parse_all_arguments(func: Callable) -> Dict[str, Any]:
    """determine all positional and named arguments as a dict"""
    args = {}

    func_args = inspect.signature(func)
    for itm in list(func_args.parameters)[1:]:
        param = func_args.parameters[itm]
        if param.default is not param.empty:
            args[param.name] = param.default
    return args


def memoize(func: Callable) -> Callable:
    """quick memoize decorator for class instance methods
    NOTE: this assumes that the class that the functions to be
    memoized already has a memoized and refresh_interval
    property"""

    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        """wrap it up and store info in a cache"""
        pass

    return wrapper


def str_or_unicode(text: str) -> str:
    """handle python 3 unicode"""
    encoding = sys.stdout.encoding
    return text.encode(encoding).decode(encoding)


def is_relative_url(url: str) -> Optional[bool]:
    """simple method to determine if a url is relative or absolute"""
    return url.find("://") <= 0 and not url.startswith("//") if not url.startswith("#") else None
