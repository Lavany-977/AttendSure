# AttendSure

An intelligent, proxy-resistant attendance management system designed
to improve the reliability, efficiency and transparency of attendance
collection in educational institutions.

> Project Status: Under Development

## Problem Statement

Traditional attendance systems face several challenges:

- Manual roll calls consume valuable lecture time.
- QR codes can be shared with absent students.
- Proximity-based systems may verify a device without verifying
  the identity of its owner.
- Students often lack convenient access to their attendance statistics.
- Large classrooms make individual attendance verification difficult.

AttendSure aims to address these challenges through a software-based
attendance management platform.

## Objectives

- Reduce proxy attendance.
- Minimise classroom time spent recording attendance.
- Support simultaneous attendance submissions.
- Provide transparent, course-wise attendance records.
- Enable students to monitor and plan their attendance.
- Minimise dependence on dedicated classroom hardware.
- Protect student privacy and provide accessible alternatives.

## Planned Features

### Student

- Authentication and profile management
- Course enrolment
- Attendance check-in
- Attendance history
- Subject-wise attendance analytics
- Attendance recovery calculator
- Attendance correction requests

### Professor

- Course management
- Attendance session creation
- Real-time attendance monitoring
- Attendance correction management
- Attendance report generation
- CSV and Excel export

### Verification

- Bluetooth Low Energy based session discovery
- Facial identity verification
- Facial liveness detection
- Duplicate attendance prevention
- Time-limited attendance sessions

## Proposed Technology Stack

| Component | Technology |
|-----------|------------|
| Backend | Python, FastAPI |
| Database | PostgreSQL |
| Mobile Application | Flutter, Dart |
| Computer Vision | OpenCV |
| Deep Learning | PyTorch |
| Machine Learning | Scikit-learn |
| Data Processing | NumPy, Pandas |
| Deployment | Docker |
| Version Control | Git, GitHub |

## Development Roadmap

- [x] Project initialisation
- [x] Python virtual environment setup
- [ ] Backend development
- [ ] Database design
- [ ] Authentication and authorisation
- [ ] Course management
- [ ] Attendance management
- [ ] Attendance analytics
- [ ] Mobile application development
- [ ] Bluetooth integration
- [ ] Facial verification
- [ ] Liveness detection
- [ ] Classroom presence research
- [ ] Performance testing
- [ ] Deployment

## Research Directions

The project will investigate techniques for distinguishing classroom
presence from nearby physical proximity, including acoustic signal
processing, Bluetooth measurements and machine learning based
sensor fusion.

Verification accuracy, scalability, false acceptance rates and false
rejection rates will be evaluated experimentally.

## Privacy and Limitations

AttendSure is intended to reduce proxy attendance. It does not claim
to guarantee physical presence or eliminate all forms of impersonation.

Biometric research and testing will require appropriate consent,
authorisation, privacy safeguards and accessible alternatives.

## Author

**Lavany**

B.Tech Mathematics and Computing  
Indian Institute of Technology Mandi