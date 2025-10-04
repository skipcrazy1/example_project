from app.dao.base import BaseDAO
from app.majors.model import Major


class MajorsDAO(BaseDAO):
    model = Major