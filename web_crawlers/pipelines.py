import os
import uuid

from PIL.ImageFile import ImageFile
from PIL import Image as PILImage

from dag_utils.consts import FORMATTED_IMAGES_PATH
from dag_utils.databases.chroma_database import ChromaDatabase
from dag_utils.facial_recognition_utils.facial_recognition import extract_facial_embeddings
from web_crawlers.settings import IMAGES_STORE

IMAGE_FORMAT: str = "JPG"
MAX_IMAGE_SIZE: tuple[int, int] = (240, 240)


class ResizeImagesPipeline:
    def process_item(self, item, spider):
        images_info = item["images"]

        for image_info in images_info:
            image_path = os.path.join(IMAGES_STORE, image_info["path"])
            loaded_image = PILImage.open(image_path)
            new_path = self._resize_image(loaded_image)
            loaded_image.close()
            os.remove(image_path)
            image_info["path"] = new_path

        return item

    @staticmethod
    def _resize_image(image: ImageFile) -> str:
        image_name = os.path.basename(image.filename).split(".")[0]
        new_image_name = f"{image_name}.{IMAGE_FORMAT.lower()}"

        if image.height > MAX_IMAGE_SIZE[1] or image.width > MAX_IMAGE_SIZE[0]:
            image.thumbnail(MAX_IMAGE_SIZE)

        new_image_path = os.path.join(FORMATTED_IMAGES_PATH, new_image_name)
        with open(new_image_path, "wb+") as new_image_file:
            new_image = image.convert("RGB")
            new_image.save(new_image_file)

        return new_image_path

class ChromaDBPipeline:
    def process_item(self, item, spider):
        images = item["images"]
        page_url = item["page_url"]
        db = ChromaDatabase()

        for image in images:
            image_name = image["path"].split("\\")[-1]
            embeddings = extract_facial_embeddings(image["path"])

            for embedding in embeddings:
                id = str(uuid.uuid4())
                embedding_vector = embedding["embedding"]
                facial_area = embedding["facial_area"]
                db.add_data(ids=[id], embeddings=[embedding_vector], metadatas=[{"image_name": image_name, "page_url": page_url, **facial_area}])
        return item