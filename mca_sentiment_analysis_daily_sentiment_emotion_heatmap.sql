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
-- Table structure for table `daily_sentiment_emotion_heatmap`
--

DROP TABLE IF EXISTS `daily_sentiment_emotion_heatmap`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `daily_sentiment_emotion_heatmap` (
  `id` int NOT NULL AUTO_INCREMENT,
  `comment_date` date NOT NULL,
  `sentiment_label` varchar(50) NOT NULL,
  `emotion_label` varchar(50) NOT NULL,
  `count` int DEFAULT NULL,
  `percentage` decimal(5,2) DEFAULT NULL,
  `created_at` timestamp NULL DEFAULT (now()),
  PRIMARY KEY (`id`),
  UNIQUE KEY `uq_heatmap` (`comment_date`,`sentiment_label`,`emotion_label`)
) ENGINE=InnoDB AUTO_INCREMENT=22 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `daily_sentiment_emotion_heatmap`
--

LOCK TABLES `daily_sentiment_emotion_heatmap` WRITE;
/*!40000 ALTER TABLE `daily_sentiment_emotion_heatmap` DISABLE KEYS */;
INSERT INTO `daily_sentiment_emotion_heatmap` VALUES (1,'2025-09-22','neutral','joy',33,75.00,'2025-10-01 16:02:54'),(2,'2025-09-22','negative','joy',3,8.11,'2025-10-01 16:02:54'),(3,'2025-09-22','positive','joy',19,100.00,'2025-10-01 16:02:54'),(4,'2025-09-22','negative','sadness',30,81.08,'2025-10-01 16:02:54'),(5,'2025-09-22','neutral','fear',7,15.91,'2025-10-01 16:02:54'),(6,'2025-09-22','negative','anger',4,10.81,'2025-10-01 16:02:54'),(7,'2025-09-22','neutral','anger',4,9.09,'2025-10-01 16:02:54');
/*!40000 ALTER TABLE `daily_sentiment_emotion_heatmap` ENABLE KEYS */;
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
