from typing import List, Optional
import strawberry
from fastapi import FastAPI
from strawberry.fastapi import GraphQLRouter

# ===== БД =====
notifications_db = []
current_id = 1


# ===== TYPE =====
@strawberry.type
class Notification:
    id: int
    message: str
    channel: str


# ===== QUERY =====
@strawberry.type
class Query:
    @strawberry.field
    def notifications(self) -> List[Notification]:
        return notifications_db

    @strawberry.field
    def notification(self, id: int) -> Optional[Notification]:
        return next((n for n in notifications_db if n.id == id), None)


# ===== MUTATION =====
@strawberry.type
class Mutation:
    @strawberry.mutation
    def create_notification(self, message: str, channel: str) -> Notification:
        global current_id
        notif = Notification(
            id=current_id,
            message=message,
            channel=channel
        )
        notifications_db.append(notif)
        current_id += 1
        return notif


# ===== SCHEMA =====
schema = strawberry.Schema(query=Query, mutation=Mutation)

# ===== SERVER =====
app = FastAPI()
app.include_router(GraphQLRouter(schema), prefix="/graphql")
