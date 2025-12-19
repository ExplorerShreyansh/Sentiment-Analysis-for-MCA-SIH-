-- MySQL dump 10.13  Distrib 8.0.38, for Win64 (x86_64)
--
-- Host: localhost    Database: mca_sentiment_analysis
-- ------------------------------------------------------
-- Server version	8.0.39

/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!50503 SET NAMES utf8 */;
/*!40103 SET @OLD_TIME_ZONE=@@TIME_ZONE */;
/*!40103 SET TIME_ZONE='+00:00' */;
/*!40014 SET @OLD_UNIQUE_CHECKS=@@UNIQUE_CHECKS, UNIQUE_CHECKS=0 */;
/*!40014 SET @OLD_FOREIGN_KEY_CHECKS=@@FOREIGN_KEY_CHECKS, FOREIGN_KEY_CHECKS=0 */;
/*!40101 SET @OLD_SQL_MODE=@@SQL_MODE, SQL_MODE='NO_AUTO_VALUE_ON_ZERO' */;
/*!40111 SET @OLD_SQL_NOTES=@@SQL_NOTES, SQL_NOTES=0 */;

--
-- Table structure for table `daily_comment_analysis_summary`
--

DROP TABLE IF EXISTS `daily_comment_analysis_summary`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `daily_comment_analysis_summary` (
  `id` int NOT NULL AUTO_INCREMENT,
  `comment_date` date NOT NULL,
  `category_type` enum('sentiment','emotion') NOT NULL,
  `category_label` varchar(50) NOT NULL,
  `count` int DEFAULT NULL,
  `percentage` decimal(5,2) DEFAULT NULL,
  `created_at` timestamp NULL DEFAULT (now()),
  PRIMARY KEY (`id`),
  UNIQUE KEY `uq_analysis` (`comment_date`,`category_type`,`category_label`)
) ENGINE=InnoDB AUTO_INCREMENT=15 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `daily_comment_analysis_summary`
--

LOCK TABLES `daily_comment_analysis_summary` WRITE;
/*!40000 ALTER TABLE `daily_comment_analysis_summary` DISABLE KEYS */;
INSERT INTO `daily_comment_analysis_summary` VALUES (1,'2025-09-22','sentiment','neutral',44,44.00,'2025-10-01 06:36:35'),(2,'2025-09-22','sentiment','negative',37,37.00,'2025-10-01 06:36:35'),(3,'2025-09-22','sentiment','positive',19,19.00,'2025-10-01 06:36:35'),(4,'2025-09-22','emotion','joy',55,55.00,'2025-10-01 06:36:35'),(5,'2025-09-22','emotion','sadness',30,30.00,'2025-10-01 06:36:35'),(6,'2025-09-22','emotion','fear',7,7.00,'2025-10-01 06:36:35'),(7,'2025-09-22','emotion','anger',8,8.00,'2025-10-01 06:36:35');
/*!40000 ALTER TABLE `daily_comment_analysis_summary` ENABLE KEYS */;
UNLOCK TABLES;
/*!40103 SET TIME_ZONE=@OLD_TIME_ZONE */;

/*!40101 SET SQL_MODE=@OLD_SQL_MODE */;
/*!40014 SET FOREIGN_KEY_CHECKS=@OLD_FOREIGN_KEY_CHECKS */;
/*!40014 SET UNIQUE_CHECKS=@OLD_UNIQUE_CHECKS */;
/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
/*!40111 SET SQL_NOTES=@OLD_SQL_NOTES */;

-- Dump completed on 2025-12-14 20:40:25
