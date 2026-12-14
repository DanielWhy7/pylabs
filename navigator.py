import csv
import os
from typing import Dict, List

from iterator import CoverPathIterator


class DatasetExhaustedError(Exception):
  """
  Raised when the Lab No. 2 iterator has no further annotation records left.
  """


def resolve_image_path(record: Dict[str, str], annotation_path: str) -> str:
  """
  Resolves a usable filesystem path for one annotation record.

  The annotation file stores absolute paths produced on the machine that ran
  the scraper, so those may be stale after the dataset is moved or cloned.
  This helper falls back to the portable relative path and to the bare file
  name stored next to the annotation file.
  :param record: single record returned by the iterator
  :param annotation_path: path to the annotation CSV that produced the record
  :return: first existing candidate path, or the absolute path if none exists
  """
  absolute_path: str = record.get("absolute_path", "").strip()
  relative_path: str = record.get("relative_path", "").strip()
  annotation_dir: str = os.path.dirname(os.path.abspath(annotation_path))
  basename: str = os.path.basename(absolute_path or relative_path)

  candidates: List[str] = [
    absolute_path,
    relative_path,
    os.path.join(annotation_dir, relative_path) if relative_path else "",
    os.path.join(annotation_dir, basename) if basename else "",
  ]

  for candidate in candidates:
    if candidate and os.path.isfile(candidate):
      return candidate

  return absolute_path or relative_path


def count_annotation_rows(annotation_path: str) -> int:
  """
  Counts usable records in an annotation file without downloading anything.
  :param annotation_path: path to the annotation CSV
  :return: number of rows containing at least one path
  """
  if not os.path.exists(annotation_path):
    raise FileNotFoundError(f"Annotation file not found: '{annotation_path}'")

  with open(annotation_path, mode="r", newline="", encoding="utf-8") as stream:
    reader = csv.reader(stream)
    try:
      next(reader)
    except StopIteration:
      return 0

    return sum(1 for row in reader if row and row[0].strip())


class DatasetNavigator:
  """
  History-aware wrapper around the Lab No. 2 `CoverPathIterator`.

  Every forward step pulls the next record through the original iterator
  (`next(iterator)`), while already visited records are cached so the GUI can
  also walk backwards. The iterator itself is single-pass, so `restart()`
  rebuilds it from the annotation file.
  """

  def __init__(self, annotation_path: str) -> None:
    """
    Opens the annotation file and pins the record counter.
    :param annotation_path: path to the Lab No. 2 annotation CSV
    :raises FileNotFoundError: if the annotation file is missing
    """
    self.annotation_path: str = os.path.abspath(annotation_path)
    self.total: int = count_annotation_rows(self.annotation_path)
    self._history: List[Dict[str, str]] = []
    self._cursor: int = -1
    self._exhausted: bool = False
    self._iterator: CoverPathIterator = CoverPathIterator(self.annotation_path)

  @property
  def position(self) -> int:
    """
    One-based index of the record currently shown, 0 when nothing is loaded.
    """
    return self._cursor + 1

  @property
  def loaded(self) -> int:
    """
    Number of records pulled from the iterator so far.
    """
    return len(self._history)

  @property
  def exhausted(self) -> bool:
    """
    True once `next()` hit the end of the annotation file.
    """
    return self._exhausted

  def current(self) -> Dict[str, str] | None:
    """
    Returns the visible record without consuming the iterator.
    :return: record dictionary, or None if nothing has been loaded yet
    """
    if 0 <= self._cursor < len(self._history):
      return self._history[self._cursor]
    return None

  def next(self) -> Dict[str, str]:
    """
    Pulls the following record from the Lab No. 2 iterator.
    :return: record dictionary with absolute and relative paths
    :raises DatasetExhaustedError: when the annotation file is fully consumed
    """
    try:
      record: Dict[str, str] = next(self._iterator)
    except StopIteration as exc:
      self._exhausted = True
      raise DatasetExhaustedError(
        f"No more records in '{self.annotation_path}'"
      ) from exc

    self._history.append(record)
    self._cursor = len(self._history) - 1
    return record

  def previous(self) -> Dict[str, str] | None:
    """
    Steps back through the cached history.
    :return: previous record, or None when the first record is already shown
    """
    if self._cursor <= 0:
      return None

    self._cursor -= 1
    return self._history[self._cursor]

  def restart(self) -> Dict[str, str]:
    """
    Rebuilds the iterator from disk and returns the first record again.
    :return: first record of the annotation file
    :raises DatasetExhaustedError: if the annotation file has no records
    """
    self.close()
    self._history = []
    self._cursor = -1
    self._exhausted = False
    self._iterator = CoverPathIterator(self.annotation_path)
    return self.next()

  def close(self) -> None:
    """
    Releases the file handle held by the underlying iterator.
    """
    self._iterator.close()
