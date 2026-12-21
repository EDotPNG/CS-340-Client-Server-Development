# CS-340 Client/Server Development Portfolio

## Grazioso Salvare Rescue Dashboard

For this project, I developed a MongoDB-backed dashboard to help Grazioso Salvare review shelter animal records and identify possible candidates for search-and-rescue training. Project One focused on building a reusable Python CRUD module, while Project Two used that module to support an interactive dashboard with rescue-type filters, an animal data table, a breed distribution chart, and a map showing the selected animal's location.

### Project Artifacts

- `CRUD_Python_Module.py` - Reusable MongoDB create, read, update, and delete operations.
- `ProjectTwoDashboard.ipynb` - Interactive dashboard created with Python, Dash, Plotly, and Dash Leaflet.
- `CS340 - Project Two README - Elijah Burrell.docx` - Project overview, setup instructions, technical decisions, and screenshots of the completed dashboard.

The dashboard was developed and tested in the SNHU Codio environment. To reproduce it, the Austin Animal Center dataset must be imported into the `aac.animals` MongoDB collection, and the original Grazioso Salvare logo PNG must be placed alongside the notebook. The completed Codio notebook uses a lab credential, which is embedded in the original file. The unmodified notebook should not be uploaded to a public repository while that credential is active. The database password should be removed from source code and rotated before sharing publicly.

## How do you write programs that are maintainable, readable, and adaptable?

I try to keep different responsibilities separated so that I can make changes without having to rewrite everything. In Project One, I created an `AnimalShelter` class that handles the MongoDB connection and the create, read, update, and delete operations. When I started Project Two, I was able to import that class into the dashboard instead of writing new database code for every component. That made the dashboard easier to work on because I could focus on the filtering, table, chart, and map without changing how database access worked. Keeping the methods organized and using clear comments also makes the code easier to revisit. I could reuse this CRUD module for another shelter application, an API, or a different interface that needs access to the same collection.

## How do you approach a problem as a computer scientist?

I start by figuring out what the client is actually trying to accomplish and then break the problem into smaller pieces. Grazioso Salvare needed a way to search thousands of animal records using specific rescue preferences, so I first worked with the dataset and MongoDB queries. After that, I connected those queries to the dashboard controls and tested whether the table, chart, and map responded correctly. This project felt different from assignments that focused on one program because the database, Python module, and user interface all needed to work together. I also had to troubleshoot the Codio dashboard preview before I could test the finished application. In future projects, I would follow a similar process by checking the data structure first, testing queries independently, and then building and testing each interface feature.

## What do computer scientists do, and why does it matter?

Computer scientists use software and data to solve problems and make processes more useful, reliable, and efficient. In this project, the goal was not just to display animal records. It was to make those records easier for Grazioso Salvare to search and compare. Instead of manually reviewing thousands of entries, a user can choose a rescue category, see matching animals, compare breeds, and inspect a selected animal's location. That saves time and helps the organization apply its screening criteria more consistently. The dashboard does not determine whether a dog is ready for rescue work, but it can make the first step of identifying possible candidates much easier.

## AI Use Acknowledgment

ChatGPT assisted with drafting and editing this portfolio reflection and preparing the portfolio files. I reviewed the content and tested the dashboard functionality in Codio.
