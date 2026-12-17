# Syllanova development Journal

### Day-1:

I started making Syllanova with the goal of creating a website/app which helps students track their progress through a set syllabus.

I decided to use HTML, Python and CSS with Python and Flask for backend, HTML for web structure and CSS for styling.

### What i did:

- Started the project
- created the python environment and installed Flask
- setup the initial structure and app.py
- made the basic skeleton of the project
- created the database for subjects
- connected everything together

### What i learnt:

- What flask is and how it connects python and webpages
- how flask operates
- usage of virtual environments
- jinja templates

### Challenges faced:

a few database related issues occurred due to incorrect connections between the backend and frontends

### Progress:

Basic skeleton is done, actual functionality is next

### Day-2:

### What i did:
- Integrated SQLite to store subjects and chapters
- Linked chapters table to subjects table
- added a chapter addition page with a dropdown menu to choose subject
- used Jinja2 loops to show chapters with their corresponding subjects

### What i learnt:

- How SQLite stores data
- how SQLite retrieves info from multiple tables
- how flask processes form submissions
- basics of data migration and schema inspection

### Challenges faced:
- Multiple failed attempts at joining the subjects with chapters
- Jinja2 template errors
- several syntax errors due to typos
- Errors like "Got a 'no such column: name'" which i fixed by using PRAGMA and ALTER TABLE fixes

### Progress:

You can now add subjects and chapters and see them under the corresponding subject

### Day-3:

### What i did:
- Added progress drop down menu where you can choose between Completed, In Progress, Not Started or Procrastinating
- You can now edit the subject and chapter names
- You can now delete the subjects and chapters
- added subject wise progress bar and percentage
- made it update instantly without refreshing

### What i learnt:
- How to tweak names and ids in a database
- learnt how to use things like "UPDATE .. WHERE id=?"
- how fetch() and javascript work in HTML to save status without reloading the page
- how to use SQL queries like COUNT(), SUM() and JOIN to calculate progress

### Challenges faced:
Nothing major but, deleting a subject only removed the subject but the chapters remained in the database but it was an easy fix

### Progress:

You can now choose your progress through a chapter and edit and delete chapters and subjects. You can see your individual subject progress and overall progress 

### Day-4:

### What i did:
- Added the ability to set exam date for each subject
- Added a confidence rating for individual chapters from 1-5
- Added countdown till set exam date

### What i learnt:
- How to work with dates and time using datetime
- How to validate data received by Flask routes before updating the database

### Challenges faced:
Had a few issues with connecting the exam date to the exam countdown but nothing System 32 destroying

### Progress:
You can now set exam dates for individual subjects and track how much time is left until each exam. You can also rate your confidence in every chapter giving you a idea on where to work on while preparing 

### Day-5:

### What i did:
- Created a dashboard page
- Added overall progress, subject wise progress, upcoming exam sorted by date, exam countdowns and an attention section with priority labels to the dashboard
- simple navigation buttons

### What i learnt:
- How to sort database results using SQL's ORDER BY
- How to combine multiple database queries to populate a dashboard

### Challenges faced:
Had to figure out how to organize the different database results and pass them to the dashboard and getting the priority label logic right

### Progress:
The dashboard is now functional. Students can view their overall progress, individual subject progress, upcoming exams and chapters that need attention all in one place

#### Syllabus page
![Syllabus page](screenshots/syllanova 15-12.png)

### Day-5:

### What i did:
- Created a dashboard page
- Added overall progress, subject wise progress, upcoming exam sorted by date, exam countdowns and an attention section with priority labels to the dashboard
- simple navigation buttons

### What i learnt:
- How to sort database results using SQL's ORDER BY
- How to combine multiple database queries to populate a dashboard

### Challenges faced:
Had to figure out how to organize the different database results and pass them to the dashboard and getting the priority label logic right

### Progress:
The dashboard is now functional. Students can view their overall progress, individual subject progress, upcoming exams and chapters that need attention all in one place

### Day-6:

### What i did:
- Updated the UI for everything with a consistent style
- Made it so that the edit form only appears when needed
- Made the UI responsive so it works on tablets and phones as well

### What i learnt:
- Using CSS Flexbox to arrange elements
- How to use media queries
- How to use one CSS file for multiple pages
- Using HTML classes to make styling easier
- How CSS specificity affects styling

### Challenges faced:
Some incorrect CSS properties made the elements like progress bars disappear and had to fix selector typos and adjust spacing to make the interface consistent

### Progress:
The UI is now complete with a much better interface

#### Main Syllabus Page
![Syllanova Main Page](screenshots/syllanova 17-12 mainpage.png)

#### Dashboard
![Syllanova Dashboard](screenshots/syllanova 17-12 dashboard.png)