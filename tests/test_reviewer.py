"""Tests for Code Reviewer"""

from codereview.reviewer import CodeReviewer


def test_reviewer():
    reviewer = CodeReviewer()
    result = reviewer.review("print('hello')")
    assert result['score'] == 100
