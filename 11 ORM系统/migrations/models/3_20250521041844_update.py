from tortoise import BaseDBAsyncClient


async def upgrade(db: BaseDBAsyncClient) -> str:
    return """
        ALTER TABLE `student` DROP FOREIGN KEY `fk_student_class_51e81c05`;
        ALTER TABLE `student` RENAME COLUMN `Class_id_id` TO `Class_id`;
        CREATE TABLE `student_course` (
    `course_id` INT NOT NULL REFERENCES `course` (`id`) ON DELETE CASCADE,
    `student_id` INT NOT NULL REFERENCES `student` (`id`) ON DELETE CASCADE
) CHARACTER SET utf8mb4 COMMENT='课程';
        ALTER TABLE `student` ADD CONSTRAINT `fk_student_class_c850fb97` FOREIGN KEY (`Class_id`) REFERENCES `class` (`id`) ON DELETE CASCADE;"""


async def downgrade(db: BaseDBAsyncClient) -> str:
    return """
        ALTER TABLE `student` DROP FOREIGN KEY `fk_student_class_c850fb97`;
        DROP TABLE IF EXISTS `student_course`;
        ALTER TABLE `student` RENAME COLUMN `Class_id` TO `Class_id_id`;
        ALTER TABLE `student` ADD CONSTRAINT `fk_student_class_51e81c05` FOREIGN KEY (`Class_id_id`) REFERENCES `class` (`id`) ON DELETE CASCADE;"""
