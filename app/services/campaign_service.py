from app.repository.campaign_repository import CampaignRepository
from app.services.base_service import BaseService


class CampaignService(BaseService):
    def __init__(self, campaign_repository: CampaignRepository):
        self.campaign_repository = campaign_repository
        super().__init__(campaign_repository)
