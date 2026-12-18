import tempfile
import unittest
from pathlib import Path

from todo import TaskStore


class TaskStoreTests(unittest.TestCase):
    def setUp(self):
        self.directory = tempfile.TemporaryDirectory()
        self.path = Path(self.directory.name) / "data" / "tasks.db"
        self.store = TaskStore(self.path)

    def tearDown(self):
        self.store.close()
        self.directory.cleanup()

    def test_tasks_can_be_added_edited_completed_and_deleted(self):
        self.store.add_task("  Buy milk  ")
        task_id, title, completed = self.store.list_tasks()[0]
        self.assertEqual((title, completed), ("Buy milk", 0))

        self.store.edit_task(task_id, "  Buy bread ")
        self.store.toggle_task(task_id)
        self.assertEqual(self.store.list_tasks(), [(task_id, "Buy bread", 1)])
        self.store.toggle_task(task_id)
        self.assertEqual(self.store.list_tasks(), [(task_id, "Buy bread", 0)])

        self.store.delete_task(task_id)
        self.assertEqual(self.store.list_tasks(), [])

    def test_blank_titles_are_rejected_without_changing_tasks(self):
        with self.assertRaises(ValueError):
            self.store.add_task("  ")
        self.store.add_task("Keep me")
        task_id = self.store.list_tasks()[0][0]
        with self.assertRaises(ValueError):
            self.store.edit_task(task_id, "\t")
        self.assertEqual(self.store.list_tasks(), [(task_id, "Keep me", 0)])

    def test_tasks_persist_when_reopened(self):
        self.store.add_task("Remember me")
        self.store.close()
        self.store = TaskStore(self.path)
        self.assertEqual(self.store.list_tasks()[0][1:], ("Remember me", 0))


if __name__ == "__main__":
    unittest.main()
