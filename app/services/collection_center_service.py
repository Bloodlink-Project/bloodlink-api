from app.repository.collection_center_repository import CollectionCenterRepository
from app.services.base_service import BaseService


class CollectionCenterService(BaseService):
    def __init__(self, collection_center_repository: CollectionCenterRepository):
        self.collection_center_repository = collection_center_repository
        super().__init__(collection_center_repository)
