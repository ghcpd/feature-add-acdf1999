"""Tests for custom separator behavior when used with indentation."""
import simplejson as json
from simplejson.compat import StringIO


class TestCustomSeparatorsWithIndent:
    """Verify that user-provided separators are respected when indent is set."""

    def test_custom_item_separator_with_indent_zero(self):
        """When indent=0 and an explicit item separator is given,
        the explicit separator must be used, not overridden."""
        lst = [1, 2, 3, 4]
        result = json.dumps(lst, indent=0, separators=(', ', ': '))
        # Each item should be separated by ', ' followed by a newline
        assert result == '[\n1, \n2, \n3, \n4\n]'

    def test_custom_item_separator_with_indent_string(self):
        """When indent is a string and custom separators are provided,
        the custom item separator must be preserved."""
        data = {"a": 1, "b": 2}
        result = json.dumps(data, indent='  ', sort_keys=True,
                            separators=(' , ', ' : '))
        # The custom separators should appear in the output
        assert ' , ' in result
        assert ' : ' in result

    def test_custom_item_separator_with_indent_int(self):
        """indent as an integer plus custom separators must use
        the user-supplied item separator."""
        lst = [10, 20]
        result = json.dumps(lst, indent=2, separators=(' ; ', ': '))
        # Items separated by ' ; ' plus the indentation newlines
        assert '10 ; ' in result

    def test_default_separator_with_indent(self):
        """Without explicit separators, indent should use compact ','."""
        lst = [1, 2, 3]
        result = json.dumps(lst, indent=0)
        # Default behavior with indent: item_separator should be ','
        assert result == '[\n1,\n2,\n3\n]'

    def test_dump_custom_item_separator_with_indent(self):
        """json.dump (to file-like) must also honor custom separators."""
        sio = StringIO()
        json.dump([1, 2, 3], sio, indent=0, separators=(', ', ': '))
        assert sio.getvalue() == '[\n1, \n2, \n3\n]'

    def test_encoder_class_custom_separator_with_indent(self):
        """Using JSONEncoder class directly, custom separators must work
        when indent is set."""
        encoder = json.JSONEncoder(indent=2, separators=(' | ', ': '),
                                   sort_keys=True)
        result = encoder.encode({"x": 1, "y": 2})
        assert ' | ' in result

    def test_mixed_separator_with_indent_dict(self):
        """Dict encoding: custom key and item separators with indent."""
        data = {"key1": "val1", "key2": "val2"}
        result = json.dumps(data, indent='  ', sort_keys=True,
                            separators=(' ,', ' : '))
        lines = result.strip().split('\n')
        # The first key-value pair should not have a leading separator,
        # but subsequent ones should use the custom ' ,' item separator.
        found_custom_sep = any(' ,' in line for line in lines)
        assert found_custom_sep, (
            "Custom item separator ' ,' not found in output: %r" % result)
