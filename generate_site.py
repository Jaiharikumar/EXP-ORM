from registration.models import CourseRegistration
from html import escape
from pathlib import Path

records = CourseRegistration.objects.order_by("registration_id")

rows = ""

for record in records:
    values = [
        record.registration_id,
        record.student_name,
        record.register_number,
        record.course_name,
        record.department,
        record.semester,
        record.email
    ]
    rows += "<tr>" + "".join(
        f"<td>{escape(str(value))}</td>" for value in values
    ) + "</tr>"

page = """
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Course Registration Database</title>
<style>
body {
    font-family: Arial, sans-serif;
    background: #f0f4f8;
    margin: 0;
}
header {
    background: #174b68;
    color: white;
    text-align: center;
    padding: 25px;
}
main {
    width: 95%;
    margin: 25px auto;
}
.details {
    background: white;
    padding: 20px;
    border-radius: 6px;
    margin-bottom: 20px;
}
.table-container {
    overflow-x: auto;
}
table {
    width: 100%;
    border-collapse: collapse;
    background: white;
}
th, td {
    border: 1px solid #ccc;
    padding: 12px;
    text-align: left;
}
th {
    background: #174b68;
    color: white;
}
tr:nth-child(even) {
    background: #eaf2f7;
}
footer {
    text-align: center;
    padding: 20px;
    color: #555;
}
</style>
</head>
<body>
<header>
<h1>Course Registration Database</h1>
<p>Saveetha Engineering College</p>
</header>
<main>
<div class="details">
<h2>EX02 - Django ORM Web Application</h2>
<p><b>Name:</b> Jaiharikumar S</p>
<p><b>Register Number:</b> 26013148</p>
<p><b>Department:</b> B.E. CSE</p>
<p><b>Total Records:</b> RECORD_COUNT</p>
<p>Static demonstration of records retrieved using Django ORM.</p>
</div>
<h2>Registered Courses</h2>
<div class="table-container">
<table>
<thead>
<tr>
<th>ID</th>
<th>Student Name</th>
<th>Register Number</th>
<th>Course Name</th>
<th>Department</th>
<th>Semester</th>
<th>Email</th>
</tr>
</thead>
<tbody>
TABLE_ROWS
</tbody>
</table>
</div>
</main>
<footer>
Developed by Jaiharikumar S | EX02 - ORM
</footer>
</body>
</html>
"""

page = page.replace("TABLE_ROWS", rows)
page = page.replace("RECORD_COUNT", str(records.count()))

Path("index.html").write_text(page, encoding="utf-8")

print("Website created successfully!")
