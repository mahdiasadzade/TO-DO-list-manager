from project import get_next_id, reader
import os
import csv


def test_get_next_id_when_file_not_exists():
    if os.path.exists("tasks.csv"):
        os.remove("tasks.csv")

    assert get_next_id() == 1


def test_reader_when_file_not_exists():
    if os.path.exists("tasks.csv"):
        os.remove("tasks.csv")

    assert reader() == []


def test_reader_with_data():
    with open("tasks.csv", "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow([
            "ID",
            "Title",
            "Description",
            "Time Created",
            "Target Day",
            "Due Date",
            "Status"
        ])
        writer.writerow([
            1,
            "Study Python",
            "Finish CS50P",
            "2026-04-28",
            7,
            "2026-05-05",
            "Pending"
        ])

    data = reader()

    assert len(data) == 1
    assert data[0]["Title"] == "Study Python"
    assert data[0]["Status"] == "Pending"