"""Modul logika CampusFlow: model data, validasi, dan pengolahan tugas."""

from datetime import datetime
from zoneinfo import ZoneInfo

ZONA_WAKTU = ZoneInfo("Asia/Jakarta")


def hari_ini():
    """Tanggal hari ini menurut WIB, tidak bergantung pada jam server."""
    return datetime.now(ZONA_WAKTU).date()


class Task:
    """Merepresentasikan satu aktivitas yang harus dikerjakan."""

    def __init__(
        self, task_id, title, course, deadline, priority,
        estimated_hours, status="Belum mulai"
    ):
        self.task_id = int(task_id)
        self.title = title.strip()
        self.course = course.strip()
        self.deadline = deadline
        self.priority = priority
        self.estimated_hours = float(estimated_hours)
        self.status = status

    def days_remaining(self, today=None):
        """Menghitung selisih hari menuju deadline."""
        if today is None:
            today = hari_ini()
        return (self.deadline - today).days

    def mark_status(self, new_status):
        """Mengubah status setelah memeriksa pilihan yang valid."""
        allowed = ("Belum mulai", "Dikerjakan", "Selesai")
        if new_status not in allowed:
            raise ValueError("Status tidak dikenal.")
        self.status = new_status
    
    def category_name(self):
        return "Akademik"

    def to_dict(self):
        """Mengubah objek menjadi dictionary agar mudah ditampilkan."""
        return {
            "ID": self.task_id,
            "Jenis": self.category_name(),
            "Tugas": self.title,
            "Mata kuliah/Organisasi": self.course,
            "Deadline": self.deadline.strftime("%d-%m-%Y"),
            "Prioritas": self.priority,
            "Estimasi (jam)": self.estimated_hours,
            "Status": self.status,
            "Urgensi": get_urgency(self),
        }


class OrganizationTask(Task):
    """Jenis tugas turunan untuk aktivitas organisasi mahasiswa."""

    def category_name(self):
        return "Organisasi"


def create_task(task_id, title, course, deadline, priority,
                estimated_hours, category, status="Belum mulai"):
    """Membuat objek sesuai kategori tugas (penerapan inheritance)."""
    if category == "Organisasi":
        return OrganizationTask(
            task_id, title, course, deadline, priority, estimated_hours, status
        )
    return Task(task_id, title, course, deadline, priority, estimated_hours, status)


def parse_deadline(date_text):
    """Mengubah teks tanggal YYYY-MM-DD menjadi objek date."""
    try:
        return datetime.strptime(date_text.strip(), "%Y-%m-%d").date()
    except (ValueError, AttributeError):
        raise ValueError("Format deadline harus YYYY-MM-DD, contoh 2026-12-01.")


def validate_task_data(title, course, deadline_text, priority,
                       estimated_hours, category):
    """Memvalidasi input sebelum data disimpan."""
    if not title or not title.strip():
        raise ValueError("Nama tugas tidak boleh kosong.")
    if not course or not course.strip():
        raise ValueError("Mata kuliah/organisasi tidak boleh kosong.")

    deadline = parse_deadline(deadline_text)

    if priority not in ("Tinggi", "Sedang", "Rendah"):
        raise ValueError("Pilih prioritas yang tersedia.")
    if category not in ("Akademik", "Organisasi"):
        raise ValueError("Kategori tidak valid.")
    if estimated_hours <= 0:
        raise ValueError("Estimasi waktu harus lebih dari 0 jam.")

    return {
        "title": title.strip(),
        "course": course.strip(),
        "deadline": deadline,
        "priority": priority,
        "estimated_hours": float(estimated_hours),
        "category": category,
    }


def get_urgency(task, today=None):
    """Menentukan urgensi dari status, deadline, dan prioritas."""
    if task.status == "Selesai":
        return "Selesai"

    remaining = task.days_remaining(today)

    if remaining < 0:
        return "Terlambat"
    elif remaining <= 1:
        return "Sangat mendesak"
    elif remaining <= 3:
        return "Mendesak"
    elif task.priority == "Tinggi":
        return "Perlu perhatian"
    return "Normal"


def sort_tasks(tasks, today=None):
    """Mengurutkan tugas: belum selesai dahulu, lalu deadline terdekat."""
    priority_order = {"Tinggi": 0, "Sedang": 1, "Rendah": 2}

    def sort_key(task):
        completed = 1 if task.status == "Selesai" else 0
        return (
            completed,
            task.deadline,
            priority_order.get(task.priority, 3),
            task.title.lower(),
        )

    return sorted(tasks, key=sort_key)


def filter_tasks(tasks, keyword="", status="Semua", category="Semua"):
    """Mencari dan menyaring tugas berdasarkan kata, status, dan kategori."""
    results = []
    keyword = keyword.lower().strip()

    for task in tasks:
        matches_keyword = (
            keyword in task.title.lower()
            or keyword in task.course.lower()
        )
        matches_status = status == "Semua" or task.status == status
        matches_category = category == "Semua" or task.category_name() == category

        if matches_keyword and matches_status and matches_category:
            results.append(task)

    return sort_tasks(results)


def calculate_statistics(tasks):
    """Menghitung ringkasan tugas menggunakan perulangan."""
    total = len(tasks)
    completed = 0
    in_progress = 0
    pending = 0
    overdue = 0
    total_hours = 0.0
    course_summary = {}

    for task in tasks:
        total_hours += task.estimated_hours

        if task.status == "Selesai":
            completed += 1
        elif task.status == "Dikerjakan":
            in_progress += 1
        else:
            pending += 1

        if task.status != "Selesai" and task.days_remaining() < 0:
            overdue += 1

        course = task.course
        if course not in course_summary:
            course_summary[course] = {
                "total": 0,
                "selesai": 0,
                "jam": 0.0,
            }

        course_summary[course]["total"] += 1
        course_summary[course]["jam"] += task.estimated_hours
        if task.status == "Selesai":
            course_summary[course]["selesai"] += 1

    completion_rate = (completed / total * 100) if total > 0 else 0

    return {
        "total": total,
        "completed": completed,
        "in_progress": in_progress,
        "pending": pending,
        "overdue": overdue,
        "total_hours": total_hours,
        "completion_rate": completion_rate,
        "course_summary": course_summary,
    }


def next_task_id(tasks):
    """Menghasilkan ID berikutnya berdasarkan ID terbesar."""
    highest_id = 0
    for task in tasks:
        if task.task_id > highest_id:
            highest_id = task.task_id
    return highest_id + 1


def find_task_by_id(tasks, task_id):
    """Mencari satu tugas berdasarkan ID."""
    for task in tasks:
        if task.task_id == task_id:
            return task
    return None
