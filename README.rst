Welcome to Miri's Face Recognition and Image Crawler Project!
####
To run this project, first you must clone the repository to your local machine.
Make sure you have docker compose install on your local machine.
In the project's directory, run:
``docker build -t <your_image_name> .``
Place <your_image_name> in the docker-compose.yaml in the image field under airflow-common.
Now, run:
``docker compose up``
Once Airflow is up and running, open up localhost:8080 and there you'll see the two DAGs.
Set the website you'd like to crawl at WEBSITE_TO_CRAWL in the consts.py file.
Then, run the web crawl DAG.
Once the web crawl DAG has successfully finished,
you may upload your image that you'd like to find in the website into this project into the `images` directory
and write its path in IMAGE_TO_FIND in consts.py.
Run the facial recognition DAG.

To stop all containers and delete everything else, run:
docker compose down --volumes --rmi all

Libraries/Models Used
####
All libraries used are mentioned in the `requirements.txt` file.
Model used are Deepface's default models.

Architecture Decisions
####
I decided to go with an OOP approach and build the project like a Python SDK.

