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
-- Table structure for table `daily_wordcloud`
--

DROP TABLE IF EXISTS `daily_wordcloud`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `daily_wordcloud` (
  `id` int NOT NULL AUTO_INCREMENT,
  `comment_date` date NOT NULL,
  `word` varchar(100) NOT NULL,
  `count` int DEFAULT NULL,
  `percentage` decimal(5,2) DEFAULT NULL,
  `created_at` timestamp NULL DEFAULT (now()),
  PRIMARY KEY (`id`),
  UNIQUE KEY `uq_wordcloud` (`comment_date`,`word`),
  KEY `ix_daily_wordcloud_id` (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=21 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `daily_wordcloud`
--

LOCK TABLES `daily_wordcloud` WRITE;
/*!40000 ALTER TABLE `daily_wordcloud` DISABLE KEYS */;
INSERT INTO `daily_wordcloud` VALUES (1,'2025-09-22','sec',60,7.04,'2025-10-02 05:13:20'),(2,'2025-09-22','rule',40,4.69,'2025-10-02 05:13:20'),(3,'2025-09-22','filing',39,4.58,'2025-10-02 05:13:20'),(4,'2025-09-22','under',33,3.87,'2025-10-02 05:13:20'),(5,'2025-09-22','small',31,3.64,'2025-10-02 05:13:20'),(6,'2025-09-22','disclosure',24,2.82,'2025-10-02 05:13:20'),(7,'2025-09-22','norms',24,2.82,'2025-10-02 05:13:20'),(8,'2025-09-22','definition',24,2.82,'2025-10-02 05:13:20'),(9,'2025-09-22','better',21,2.46,'2025-10-02 05:13:20'),(10,'2025-09-22','penalty',20,2.35,'2025-10-02 05:13:20'),(11,'2025-09-22','late',20,2.35,'2025-10-02 05:13:20'),(12,'2025-09-22','audit',20,2.35,'2025-10-02 05:13:20'),(13,'2025-09-22','committee',20,2.35,'2025-10-02 05:13:20'),(14,'2025-09-22','responsibilities',20,2.35,'2025-10-02 05:13:20'),(15,'2025-09-22','requirements',19,2.23,'2025-10-02 05:13:20'),(16,'2025-09-22','company',17,2.00,'2025-10-02 05:13:20'),(17,'2025-09-22','should',15,1.76,'2025-10-02 05:13:20'),(18,'2025-09-22','would',14,1.64,'2025-10-02 05:13:20'),(19,'2025-09-22','included',14,1.64,'2025-10-02 05:13:20'),(20,'2025-09-22','exemptions',14,1.64,'2025-10-02 05:13:20');
/*!40000 ALTER TABLE `daily_wordcloud` ENABLE KEYS */;
UNLOCK TABLES;
/*!40103 SET TIME_ZONE=@OLD_TIME_ZONE */;

/*!40101 SET SQL_MODE=@OLD_SQL_MODE */;
/*!40014 SET FOREIGN_KEY_CHECKS=@OLD_FOREIGN_KEY_CHECKS */;
/*!40014 SET UNIQUE_CHECKS=@OLD_UNIQUE_CHECKS */;
/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
/*!40111 SET SQL_NOTES=@OLD_SQL_NOTES */;

-- Dump completed on 2025-12-14 20:40:24
