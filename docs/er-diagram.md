# Entity Relationship Diagram

```mermaid
erDiagram
 USER ||--o{ USER_ROLE : receives
 ROLE ||--o{ USER_ROLE : assigned
 ROLE ||--o{ ROLE_PERMISSION : grants
 PERMISSION ||--o{ ROLE_PERMISSION : contains
 USER ||--o| STUDENT : owns
 USER ||--o| FACULTY : owns
 DEPARTMENT ||--o{ STUDENT : contains
 DEPARTMENT ||--o{ FACULTY : employs
 DEPARTMENT ||--o{ COURSE : offers
 COURSE ||--o{ COURSE_OFFERING : scheduled_as
 FACULTY ||--o{ COURSE_OFFERING : teaches
 STUDENT ||--o{ COURSE_REGISTRATION : enrolls
 COURSE_OFFERING ||--o{ COURSE_REGISTRATION : has
 COURSE_OFFERING ||--o{ ATTENDANCE_SESSION : meets
 ATTENDANCE_SESSION ||--o{ ATTENDANCE_RECORD : records
 STUDENT ||--o{ ATTENDANCE_RECORD : receives
 COURSE_OFFERING ||--o{ TIMETABLE_SLOT : occupies
 EXAM ||--o{ EXAM_RESULT : results
 STUDENT ||--o{ EXAM_RESULT : earns
 STUDENT ||--o{ INVOICE : billed
 INVOICE ||--o{ PAYMENT : settled_by
 HOSTEL_BUILDING ||--o{ HOSTEL_ROOM : includes
 HOSTEL_ROOM ||--o{ BED : includes
 BED ||--o{ HOSTEL_ALLOCATION : allocated
 STUDENT ||--o{ HOSTEL_ALLOCATION : assigned
 USER ||--o{ NOTIFICATION : receives
 USER ||--o{ AUDIT_EVENT : performs
```

The executable schema is implemented as migrations generated from the app models. Key uniqueness constraints: student roll/enrollment number, employee ID, course code, one registration per student/offering, one attendance record per student/session, one active hostel allocation per bed/student, and one result per student/exam.
