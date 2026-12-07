
-- -----------------------------------------------------
-- Schema esquema_usuarios
-- -----------------------------------------------------
CREATE SCHEMA IF NOT EXISTS `esquema_estudiantes_cursos` DEFAULT CHARACTER SET utf8 ;
USE `esquema_estudiantes_cursos` ;

-- -----------------------------------------------------
-- Table `esquema_estudiantes_cursos`.`cursos`
-- -----------------------------------------------------

CREATE TABLE IF NOT EXISTS `esquema_estudiantes_cursos`.`cursos` (
  `id` int NOT NULL AUTO_INCREMENT,
  `nombre` varchar(45) DEFAULT NULL,
  `created_at` datetime DEFAULT NULL,
  `updated_at` datetime DEFAULT NULL,
  PRIMARY KEY (`id`)
) ENGINE=InnoDB

-- -----------------------------------------------------
-- Table `esquema_estudiantes_cursos`.`cursos`
-- -----------------------------------------------------
CREATE TABLE IF NOT EXISTS `esquema_estudiantes_cursos`.`estudiantes` (
  `id` int NOT NULL AUTO_INCREMENT,
  `nombre` varchar(45) DEFAULT NULL,
  `apellido` varchar(45) DEFAULT NULL,
  `edad` int DEFAULT NULL,
  `created_at` datetime DEFAULT NULL,
  `updated_at` datetime DEFAULT NULL,
  `curso_id` int NOT NULL,
  PRIMARY KEY (`id`,`curso_id`),
  KEY `fk_estudiantes_cursos_idx` (`curso_id`),
  CONSTRAINT `fk_estudiantes_cursos` FOREIGN KEY (`curso_id`) REFERENCES `cursos` (`id`)
) ENGINE=InnoDB