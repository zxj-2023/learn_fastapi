from tortoise import BaseDBAsyncClient


async def upgrade(db: BaseDBAsyncClient) -> str:
    return """
        ALTER TABLE `course` ADD `addr` VARCHAR(50) NOT NULL COMMENT '上课地点';
        ALTER TABLE `course` DROP COLUMN `teacher`;"""


async def downgrade(db: BaseDBAsyncClient) -> str:
    return """
        ALTER TABLE `course` ADD `teacher` VARCHAR(50) NOT NULL COMMENT '授课老师';
        ALTER TABLE `course` DROP COLUMN `addr`;"""
