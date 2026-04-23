"""
MediaWikiPage class module
"""

# MIT License
# Author: Tyler Barrus (barrust@gmail.com)

import re
from collections import OrderedDict
from decimal import Decimal
from typing import Any, Dict, Iterator, List, Optional, Tuple, Union

from bs4 import BeautifulSoup, NavigableString, Tag

from mediawiki.exceptions import (
    ODD_ERROR_MESSAGE,
    DisambiguationError,
    MediaWikiBaseException,
    MediaWikiException,
    PageError,
    RedirectError,
)
from mediawiki.utilities import is_relative_url, str_or_unicode


class MediaWikiPage:
    """MediaWiki Page Instance

    Args:
        mediawiki (MediaWiki): MediaWiki class object from which to pull
        title (str): Title of page to retrieve
        pageid (int): MediaWiki site pageid to retrieve
        redirect (bool): **True:** Follow redirects
        preload (bool): **True:** Load most properties after getting page
        original_title (str): Not to be used from the caller; used to help follow redirects
    Raises:
        :py:func:`mediawiki.exceptions.PageError`: if page provided does not exist
    Raises:
        :py:func:`mediawiki.exceptions.DisambiguationError`: if page provided is a disambiguation page
    Raises:
        :py:func:`mediawiki.exceptions.RedirectError`: if redirect is **False** and the pageid or title \
            provided redirects to another page
    Warning:
        This should never need to be used directly! Please use :func:`mediawiki.MediaWiki.page`"""

    __slots__ = [
        "mediawiki",
        "url",
        "title",
        "original_title",
        "pageid",
        "_content",
        "_revision_id",
        "_parent_id",
        "_html",
        "_soup",
        "_images",
        "_references",
        "_categories",
        "_coordinates",
        "_links",
        "_redirects",
        "_backlinks",
        "_langlinks",
        "_summary",
        "_sections",
        "_table_of_contents",
        "_logos",
        "_hatnotes",
        "_wikitext",
        "_preview",
    ]

    def __init__(
        self,
        mediawiki,
        title: Optional[str] = None,
        pageid: Optional[int] = None,
        redirect: bool = True,
        preload: bool = False,
        original_title: str = "",
    ):
        self.mediawiki = mediawiki
        self.url: Optional[str] = None
        if title is not None:
            self.title = title
            self.original_title = original_title or title
        elif pageid is not None:
            self.pageid = pageid
        else:
            raise ValueError("Either a title or a pageid must be specified")

        self._content: Optional[str] = None
        self._revision_id: Optional[int] = None
        self._parent_id: Optional[int] = None
        self._html: Union[bool, str] = False  # None signifies nothing returned...
        self._images: Optional[List[str]] = None
        self._references: Optional[List[str]] = None
        self._categories: Optional[List[str]] = None
        self._coordinates: Union[bool, None, Tuple[Decimal, Decimal]] = False  # None signifies nothing returned...
        self._links: Optional[List[str]] = None
        self._redirects: Optional[List[str]] = None
        self._backlinks: Optional[List[str]] = None
        self._langlinks: Optional[Dict[str, str]] = None
        self._summary: Optional[str] = None
        self._sections: Optional[List[str]] = None
        self._table_of_contents: Optional[Dict[str, Any]] = None
        self._logos: Optional[List[str]] = None
        self._hatnotes: Optional[List[str]] = None
        self._soup: Optional[BeautifulSoup] = None
        self._wikitext: Optional[str] = None
        self._preview: Optional[Dict[str, str]] = None

        self.__load(redirect=redirect, preload=preload)

        preload_props = [
            "content",
            "summary",
            "images",
            "references",
            "links",
            "sections",
            "redirects",
            "coordinates",
            "backlinks",
            "categories",
        ]
        if preload:
            for prop in preload_props:
                getattr(self, prop)

    # end __init__

    def __repr__(self):
        """repr"""
        return self.__str__()

    def __unicode__(self):
        """python 2.7 unicode"""
        return f"""<MediaWikiPage '{self.title}'>"""

    def __str__(self):
        """python > 3 unicode python 2.7 byte str"""
        return str_or_unicode(self.__unicode__())

    def __eq__(self, other):
        """base eq function"""
        try:
            return self.pageid == other.pageid and self.title == other.title and self.url == other.url
        except AttributeError:
            return False

    # Properties
    def _pull_content_revision_parent(self) -> Tuple[Optional[str], Optional[int], Optional[int]]:
        """combine the pulling of these three properties"""
        pass

    @property
    def content(self) -> str:
        """str: The page content in text format

        Note:
            Not settable
        Note:
            Side effect is to also get revision_id and parent_id"""
        pass

    @property
    def revision_id(self) -> int:
        """int: The current revision id of the page

        Note:
            Not settable
        Note:
            Side effect is to also get content and parent_id"""
        pass

    @property
    def parent_id(self) -> int:
        """int: The parent id of the page

        Note:
            Not settable
        Note:
            Side effect is to also get content and revision_id"""
        pass

    @property
    def html(self) -> str:
        """str: HTML representation of the page

        Note:
            Not settable
        Warning:
            This can be slow for very large pages"""
        pass

    @property
    def wikitext(self) -> str:
        """str: Wikitext representation of the page

        Note:
            Not settable"""
        pass

    @property
    def images(self) -> List[str]:
        """list: Images on the page

        Note:
            Not settable"""
        pass

    @property
    def logos(self) -> List[str]:
        """list: Parse images within the infobox signifying either the main image or logo

        Note:
            Not settable
        Note:
            Side effect is to also pull the html which can be slow
        Note:
            This is a parsing operation and not part of the standard API"""
        pass

    @property
    def hatnotes(self) -> List[str]:
        """list: Parse hatnotes from the HTML

        Note:
            Not settable
        Note:
            Side effect is to also pull the html which can be slow
        Note:
            This is a parsing operation and not part of the standard API"""
        pass

    @property
    def references(self) -> List[str]:
        """list: External links, or references, listed anywhere on the MediaWiki page
        Note:
            Not settable
        Note
            May include external links within page that are not technically cited anywhere"""
        pass

    @property
    def categories(self) -> List[str]:
        """list: Non-hidden categories on the page

        Note:
            Not settable"""
        pass

    @property
    def coordinates(self) -> Optional[Tuple[Decimal, Decimal]]:
        """Tuple: GeoCoordinates of the place referenced; results in lat/long tuple or None if no geocoordinates present

        Note:
            Not settable
        Note:
            Requires the GeoData extension to be installed"""
        pass

    @property
    def links(self) -> List[str]:
        """list: List of all MediaWiki page links on the page

        Note:
            Not settable"""
        pass

    @property
    def redirects(self) -> List[str]:
        """list: List of all redirects to this page; **i.e.,** the titles listed here will redirect to this page title

        Note:
            Not settable"""
        pass

    @property
    def backlinks(self) -> List[str]:
        """list: Pages that link to this page

        Note:
            Not settable"""
        pass

    @property
    def langlinks(self) -> Dict[str, str]:
        """dict: Names of the page in other languages for which page is where the key is the language code
        and the page name is the name of the page in that language.

        Note:
            Not settable
        Note:
            list of all language links from the provided pages to other
            languages according to: https://www.mediawiki.org/wiki/API:Langlinks"""
        pass

    @property
    def preview(self) -> Dict[str, str]:
        """dict: Page preview information that builds the preview hover"""
        pass

    @property
    def summary(self) -> Optional[str]:
        """str: Default page summary

        Note:
            Not settable"""
        pass

    def summarize(self, sentences: int = 0, chars: int = 0) -> str:
        """Summarize page either by number of sentences, chars, or first
        section (**default**)

        Args:
            sentences (int): Number of sentences to use in summary (first `x` sentences)
            chars (int): Number of characters to use in summary (first `x` characters)
        Returns:
            str: The summary of the MediaWiki page
        Note:
            Precedence for parameters: sentences then chars; if both are 0 then the entire first section is returned"""
        pass

    @property
    def sections(self) -> List[str]:
        """list: Table of contents sections

        Note:
            Not settable"""
        pass

    @property
    def table_of_contents(self) -> Dict[str, Any]:
        """OrderedDict: Dictionary of sections and sub-sections

        Note:
            Leaf nodes are empty OrderedDict objects
        Note:
            Not Settable"""
        pass

    def section(self, section_title: Optional[str]) -> Optional[str]:
        """Plain text section content

        Args:
            section_title (str): Name of the section to pull or None for the header section
        Returns:
            str: The content of the section
        Note:
            Use **None** if the header section is desired
        Note:
            Returns **None** if section title is not found; only text between title and next \
                section or sub-section title is returned
        Note:
            Side effect is to also pull the content which can be slow
        Note:
            This is a parsing operation and not part of the standard API"""
        pass

    def parse_section_links(self, section_title: str) -> Optional[List[Tuple[str, str]]]:
        """Parse all links within a section

        Args:
            section_title (str): Name of the section to pull or, if  None is provided, \
                the links between the main heading and the first section
        Returns:
            list: List of (title, url) tuples
        Note:
            Use **None** to pull the links from the header section
        Note:
            Returns **None** if section title is not found
        Note:
            Side effect is to also pull the html which can be slow
        Note:
            This is a parsing operation and not part of the standard API"""
        pass

    # Protected Methods
    def __load(self, redirect: bool = True, preload: bool = False):
        """load the basic page information"""
        pass

    def _raise_page_error(self):
        """raise the correct type of page error"""
        pass

    def _raise_disambiguation_error(self, page: Dict, pageid: int):
        """parse and throw a disambiguation error"""
        pass

    def _handle_redirect(self, redirect: bool, preload: bool, query: Dict, page: Dict[str, Any]):
        """handle redirect"""
        pass

    def _continued_query(self, query_params: Dict[str, Any], key: str = "pages") -> Iterator[Dict[Any, Any]]:
        """Based on
        https://www.mediawiki.org/wiki/API:Query#Continuing_queries"""
        pass

    def _parse_section_links(self, id_tag: Optional[str]) -> List[Tuple[str, str]]:
        """given a section id, parse the links in the unordered list"""
        pass

    def __parse_link_info(self, link: Tag) -> Tuple[str, str]:
        """parse the <a> tag for the link"""
        pass

    def _parse_sections(self):
        """parse sections and TOC"""
        pass

    def __title_query_param(self) -> Dict[str, Any]:
        """util function to determine which parameter method to use"""
        pass

    def __pull_combined_properties(self):
        """something here..."""
        pass
