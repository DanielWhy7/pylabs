import csv
import os
from typing import Any, Dict, List

class CoverPathIterator:
  """
  Custom sequence iterator over downloaded image absolute and relative file locations
  derived from a saved laboratory annotation index sheet.
  """
  def __init__(self, annotation_path: str) -> None:
    """
    Initializes the sequence stream iterator tracking generated annotation records.
    :param annotation_path: Absolute or relative disk file path to the parsed CSV tracker metadata index.
    """
    if not os.path.exists(annotation_path):
      raise FileNotFoundError(f"Requested index manifest target not found on disk at: '{annotation_path}'")

    self.annotation_path: str = annotation_path
    self._file_stream = open(self.annotation_path, mode='r', newline='', encoding='utf-8')
    self._csv_reader = csv.reader(self._file_stream)

    try:
      self._headers: List[str] = next(self._csv_reader)
    except StopIteration:
      self._headers = []

  def __iter__(self) -> 'CoverPathIterator':
    """
    Returns the instance itself to conform to Python's standard iteration structure.
    :return: Current CoverPathIterator object context.
    """
    return self

  def __next__(self) -> Dict[str, str]:
    """
    Advances sequentially and extracts path pairs from the underlying annotation records.
    Malformed rows holding fewer than two columns are skipped instead of
    aborting the walk, and the loop keeps the walk flat rather than recursive.
    :return: Dictionary object referencing both absolute and relative filesystem paths.
    :raises StopIteration: Signifies that file row processing targets have been fully exhausted.
    """
    while True:
      try:
        row: List[str] = next(self._csv_reader)
      except StopIteration:
        self.close()
        raise StopIteration

      if len(row) < 2:
        continue

      return {
        "absolute_path": row[0].strip(),
        "relative_path": row[1].strip()
      }

  def close(self) -> None:
    """
    Releases the annotation file handle. Safe to call more than once.
    """
    if not self._file_stream.closed:
      self._file_stream.close()

  def __enter__(self) -> 'CoverPathIterator':
    """
    Enters the context manager protocol around the annotation file handle.
    :return: Current CoverPathIterator object context.
    """
    return self

  def __exit__(self, exc_type: Any, exc_value: Any, traceback: Any) -> None:
    """
    Closes the annotation file handle when leaving the context manager block.
    """
    self.close()
