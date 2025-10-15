from deepface import DeepFace

from dag_utils.consts import FORMATTED_IMAGES_PATH
from dag_utils.databases.chroma_database import ChromaDatabase


def find_similar_faces(image_path: str, threshold: float | None = None) -> set[str]:
    similar_faces = DeepFace.find(image_path, db_path="C:/Users/Muri/PycharmProjects/FaceRecognitionMobileye/images/", threshold=threshold)
    print(similar_faces)
    images = []
    for similar_face in similar_faces:
        images.append(similar_face.iloc[0][0].split("/")[-1])

    db = ChromaDatabase()
    rows = db.collection.get(image_names=images)
    page_urls = set()

    for row in rows:
        page_urls.add(row['metadatas']['page_url'])

    return page_urls

def extract_facial_embeddings(image: str):
    return DeepFace.represent(image)

if __name__ == '__main__':
    find_similar_faces("C:/Users/Muri/PycharmProjects/FaceRecognitionMobileye/images/Edwin_Booth_Hamlet_1870.jpg")