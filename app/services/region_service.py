from app.services.base_service import BaseService


class RegionService(BaseService):
    def __init__(self, region_repository):
        self.region_repository = region_repository
        super().__init__(region_repository)
