# Created and owned by Shoukhin.
import unittest,json,copy,tempfile
from pathlib import Path
from unittest.mock import MagicMock,patch
from core import run
E=json.loads(Path(__file__).with_name("example.json").read_text())
class Tests(unittest.TestCase):
    def test_fade(self):
        self.assertEqual(run(E)["opacity_keys"][-1]["frame"],71)
    def test_rgb(self):
        self.assertRaises(ValueError,run,dict(E,rgb=[0,2,0]))
    def test_overlap(self):
        self.assertRaises(ValueError,run,dict(E,fade_frames=40))
    def test_size(self):
        self.assertRaises(ValueError,run,dict(E,size=1))
    def test_graph_guard(self):
        from core import create_title
        c=MagicMock();c.GetToolList.return_value={"x":object(),"y":object()};self.assertRaises(ValueError,create_title,E,c);c.AddTool.assert_not_called()
    def test_adapter(self):
        from core import create_title
        c=MagicMock();out=MagicMock();out.GetAttrs.return_value={"TOOLS_RegID":"MediaOut"};c.GetToolList.return_value={1:out};node=c.AddTool.return_value;values={};node.SetInput.side_effect=lambda k,v:values.update({k:v});node.GetInput.side_effect=values.get;self.assertTrue(create_title(E,c)["created"]);out.ConnectInput.assert_called_once_with("Input",node);c.Unlock.assert_called_once()
    def test_unlock_on_failure(self):
        from core import create_title
        c=MagicMock();out=MagicMock();out.GetAttrs.return_value={"TOOLS_RegID":"MediaOut"};c.GetToolList.return_value={1:out};c.AddTool.return_value=None;self.assertRaises(RuntimeError,create_title,E,c);c.Unlock.assert_called_once()
