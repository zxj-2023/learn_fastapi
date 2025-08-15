from tortoise import BaseDBAsyncClient


async def upgrade(db: BaseDBAsyncClient) -> str:
    return """
        DROP TABLE IF EXISTS `student_course`;"""


async def downgrade(db: BaseDBAsyncClient) -> str:
    return """
        CREATE TABLE `student_course` (
    `course_id` INT NOT NULL REFERENCES `course` (`id`) ON DELETE CASCADE,
    `student_id` INT NOT NULL REFERENCES `student` (`id`) ON DELETE CASCADE
) CHARACTER SET utf8mb4 COMMENT='课程';"""
