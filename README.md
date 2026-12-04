# Real-Time Vehicle Analytics System

## 1. Project Overview

The **Real-Time Vehicle Analytics System** is a video-based vehicle
detection, tracking, and analytics application. Users can select or
upload an MP4 video and process it to detect vehicles. The system uses
computer vision and object detection to identify vehicles, while
tracking helps maintain vehicle identities across video frames.

The application includes a React.js dashboard, a Python Flask backend,
and a PostgreSQL database for storing vehicle analytics records.

## 2. Project Objectives

-   Detect vehicles from an MP4 video.
-   Identify vehicle categories such as cars, buses, trucks, and bikes.
-   Track detected vehicles using unique tracking IDs.
-   Identify and record vehicle color information.
-   Store vehicle analytics records in PostgreSQL.
-   Display vehicle counts and analytics on a dashboard.

## 3. Technologies Used

  -----------------------------------------------------------------------
  Technology                          Purpose
  ----------------------------------- -----------------------------------
  Python                              Main programming language for video
                                      analytics and backend logic

  Flask                               Backend API and communication
                                      between the frontend and processing
                                      logic

  React.js                            Frontend dashboard

  PostgreSQL                          Stores vehicle detection and
                                      analytics records

  OpenCV                              Video reading and frame processing

  YOLO11                              Vehicle object detection

  ByteTrack                           Tracking detected vehicles across
                                      video frames

  FFmpeg                              Video-related processing tool used
                                      in the project

  MediaMTX                            Video/streaming component used in
                                      the project

  MP4                                 Input video format used for
                                      processing
  -----------------------------------------------------------------------

*Note: FFmpeg and MediaMTX are included because they were used in the
project environment. Their exact individual responsibilities are not
specified here.*

## 4. System Workflow

1.  The user selects or uploads an MP4 video.
2.  The video is read and processed using OpenCV.
3.  YOLO11 detects vehicles in the video frames.
4.  ByteTrack tracks detected vehicles and assigns tracking IDs.
5.  Vehicle information, including type and color, is collected.
6.  Analytics records are stored in PostgreSQL.
7.  The React.js dashboard displays the available vehicle analytics.

``` text
MP4 Video
    |
    v
OpenCV Video Processing
    |
    v
YOLO11 Vehicle Detection
    |
    v
ByteTrack Vehicle Tracking
    |
    v
Python Flask Backend
    |
    +--------------------+
    |                    |
    v                    v
PostgreSQL Database   React Dashboard
    |                    |
    +--------------------+
             |
             v
      Vehicle Analytics
```

## 5. Main Features

-   MP4 video selection and processing.
-   Vehicle detection using YOLO11.
-   Vehicle tracking using ByteTrack.
-   Vehicle category identification.
-   Vehicle color information.
-   Total vehicle count.
-   Category-wise vehicle counts for cars, buses, trucks, and bikes.
-   Storage of detection and tracking information in PostgreSQL.
-   Dashboard for viewing vehicle analytics.

## 6. Vehicle Detection and Tracking

### Vehicle Detection

YOLO11 is used to detect vehicles in video frames. OpenCV is used to
read the video and process its frames. The system identifies vehicle
categories such as:

-   Car
-   Bus
-   Truck
-   Bike

### Vehicle Tracking

ByteTrack is used to track detected vehicles across frames. Tracking IDs
help distinguish and follow vehicles during video processing.

### Vehicle Color

The system collects vehicle color information as part of its analytics
records.

## 7. Database Description

PostgreSQL is used to store vehicle analytics information.

The records include:

  Information               Description
  ------------------------- -----------------------------------------
  Vehicle Type              Detected vehicle category
  Vehicle Color             Vehicle color information
  Vehicle Count             Vehicle count information
  Tracking ID               Identifier used for vehicle tracking
  Detection Date and Time   Date and time associated with detection

The database helps retain detection information so that it can be used
by the application dashboard.

## 8. Frontend Dashboard

The dashboard is developed using React.js. It presents vehicle
analytics, including:

-   Total vehicle count.
-   Car count.
-   Bus count.
-   Truck count.
-   Bike count.
-   Vehicle color information.

The React frontend communicates with the Flask backend to work with the
application's analytics data.

## 9. Installation and Setup

### Prerequisites

Install the following software before running the project:

-   Python
-   Node.js and npm
-   PostgreSQL
-   FFmpeg
-   MediaMTX

Make sure the required Python packages and frontend dependencies are
installed.

### Step 1: Clone the Repository

``` bash
git clone <YOUR_GITHUB_REPOSITORY_URL>
cd <YOUR_PROJECT_FOLDER>
```

### Step 2: Set Up the Python Backend

Open the backend folder:

``` bash
cd backend
```

Create and activate a virtual environment on Windows PowerShell:

``` powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

Install the Python dependencies:

``` bash
pip install -r requirements.txt
```

If your project does not contain a `requirements.txt` file, install the
packages listed in your project's dependency list.

### Step 3: Configure PostgreSQL

1.  Start the PostgreSQL service.
2.  Create the project database.
3.  Update the database connection settings in the backend
    configuration.
4.  Ensure the backend uses the correct database name, username,
    password, host, and port.

Do not upload real database passwords or other secrets to GitHub.

### Step 4: Set Up the React Frontend

Open a new terminal and navigate to the frontend folder:

``` bash
cd frontend
```

Install the frontend dependencies:

``` bash
npm install
```

## 10. How to Run the Project

The exact entry-point filenames and commands depend on the files in your
project.

### Start the Backend

From the backend folder, run the Flask application using its configured
entry point. For example:

``` bash
python app.py
```

If your main Python file has a different name, use that filename
instead.

### Start the Frontend

From the frontend folder, run:

``` bash
npm run dev
```

If your React project uses a different start script, use the script
defined in `package.json`.

### Process a Video

1.  Start the backend and frontend.
2.  Open the React application in your browser.
3.  Select or upload an MP4 video using the available project interface.
4.  Run the video processing workflow.
5.  View the vehicle analytics provided by the dashboard.
6.  Check PostgreSQL for the stored analytics records.

## 11. Example Project Folder Structure

The following is an illustrative structure. Actual folder and file names
may differ in your repository.

``` text
Real-Time-Vehicle-Analytics-System/
|
+-- backend/
|   +-- app.py
|   +-- requirements.txt
|   +-- database/
|   +-- detection/
|   +-- tracking/
|   +-- uploads/
|
+-- frontend/
|   +-- src/
|   +-- public/
|   +-- package.json
|
+-- videos/
|   +-- sample.mp4
|
+-- README.md
```

## 12. Future Enhancements

-   Live CCTV or IP camera integration.
-   Real-time vehicle analytics.
-   More detailed vehicle reports and visualizations.
-   Search and filter options for stored detection records.
-   Export analytics reports.
-   Improved dashboard insights.

These are possible future enhancements and are not presented as existing
features.

## 13. Project Summary

The Real-Time Vehicle Analytics System combines computer vision, object
detection, object tracking, backend development, frontend development,
and database management.

It processes MP4 videos using OpenCV and YOLO11 to detect vehicles and
uses ByteTrack to track them. Vehicle type, color, count, tracking ID,
and detection date/time information are stored in PostgreSQL. A React.js
dashboard displays the total vehicle count, category-wise counts for
cars, buses, trucks, and bikes, and vehicle color information. Flask
connects the frontend with the backend processing and database
functionality.

This project demonstrates the practical use of AI-based vehicle
detection and tracking with a full-stack web application.

## 14. Author

**Name:** `<YOUR_NAME>`{=html}

**GitHub:** `<YOUR_GITHUB_PROFILE_URL>`{=html}
