/*
SQLyog Community v13.0.1 (64 bit)
MySQL - 8.0.33 : Database - rapp
*********************************************************************
*/

/*!40101 SET NAMES utf8 */;

/*!40101 SET SQL_MODE=''*/;

/*!40014 SET @OLD_UNIQUE_CHECKS=@@UNIQUE_CHECKS, UNIQUE_CHECKS=0 */;
/*!40014 SET @OLD_FOREIGN_KEY_CHECKS=@@FOREIGN_KEY_CHECKS, FOREIGN_KEY_CHECKS=0 */;
/*!40101 SET @OLD_SQL_MODE=@@SQL_MODE, SQL_MODE='NO_AUTO_VALUE_ON_ZERO' */;
/*!40111 SET @OLD_SQL_NOTES=@@SQL_NOTES, SQL_NOTES=0 */;
CREATE DATABASE /*!32312 IF NOT EXISTS*/`rapp` /*!40100 DEFAULT CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci */ /*!80016 DEFAULT ENCRYPTION='N' */;

USE `rapp`;

/*Table structure for table `auth_group` */

DROP TABLE IF EXISTS `auth_group`;

CREATE TABLE `auth_group` (
  `id` int NOT NULL AUTO_INCREMENT,
  `name` varchar(150) NOT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `name` (`name`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

/*Data for the table `auth_group` */

/*Table structure for table `auth_group_permissions` */

DROP TABLE IF EXISTS `auth_group_permissions`;

CREATE TABLE `auth_group_permissions` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `group_id` int NOT NULL,
  `permission_id` int NOT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `auth_group_permissions_group_id_permission_id_0cd325b0_uniq` (`group_id`,`permission_id`),
  KEY `auth_group_permissio_permission_id_84c5c92e_fk_auth_perm` (`permission_id`),
  CONSTRAINT `auth_group_permissio_permission_id_84c5c92e_fk_auth_perm` FOREIGN KEY (`permission_id`) REFERENCES `auth_permission` (`id`),
  CONSTRAINT `auth_group_permissions_group_id_b120cbf9_fk_auth_group_id` FOREIGN KEY (`group_id`) REFERENCES `auth_group` (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

/*Data for the table `auth_group_permissions` */

/*Table structure for table `auth_permission` */

DROP TABLE IF EXISTS `auth_permission`;

CREATE TABLE `auth_permission` (
  `id` int NOT NULL AUTO_INCREMENT,
  `name` varchar(255) NOT NULL,
  `content_type_id` int NOT NULL,
  `codename` varchar(100) NOT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `auth_permission_content_type_id_codename_01ab375a_uniq` (`content_type_id`,`codename`),
  CONSTRAINT `auth_permission_content_type_id_2f476e4b_fk_django_co` FOREIGN KEY (`content_type_id`) REFERENCES `django_content_type` (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=85 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

/*Data for the table `auth_permission` */

insert  into `auth_permission`(`id`,`name`,`content_type_id`,`codename`) values 
(1,'Can add log entry',1,'add_logentry'),
(2,'Can change log entry',1,'change_logentry'),
(3,'Can delete log entry',1,'delete_logentry'),
(4,'Can view log entry',1,'view_logentry'),
(5,'Can add permission',2,'add_permission'),
(6,'Can change permission',2,'change_permission'),
(7,'Can delete permission',2,'delete_permission'),
(8,'Can view permission',2,'view_permission'),
(9,'Can add group',3,'add_group'),
(10,'Can change group',3,'change_group'),
(11,'Can delete group',3,'delete_group'),
(12,'Can view group',3,'view_group'),
(13,'Can add user',4,'add_user'),
(14,'Can change user',4,'change_user'),
(15,'Can delete user',4,'delete_user'),
(16,'Can view user',4,'view_user'),
(17,'Can add content type',5,'add_contenttype'),
(18,'Can change content type',5,'change_contenttype'),
(19,'Can delete content type',5,'delete_contenttype'),
(20,'Can view content type',5,'view_contenttype'),
(21,'Can add session',6,'add_session'),
(22,'Can change session',6,'change_session'),
(23,'Can delete session',6,'delete_session'),
(24,'Can view session',6,'view_session'),
(25,'Can add alert_table',7,'add_alert_table'),
(26,'Can change alert_table',7,'change_alert_table'),
(27,'Can delete alert_table',7,'delete_alert_table'),
(28,'Can view alert_table',7,'view_alert_table'),
(29,'Can add assign_pwd_table',8,'add_assign_pwd_table'),
(30,'Can change assign_pwd_table',8,'change_assign_pwd_table'),
(31,'Can delete assign_pwd_table',8,'delete_assign_pwd_table'),
(32,'Can view assign_pwd_table',8,'view_assign_pwd_table'),
(33,'Can add broadcast_table',9,'add_broadcast_table'),
(34,'Can change broadcast_table',9,'change_broadcast_table'),
(35,'Can delete broadcast_table',9,'delete_broadcast_table'),
(36,'Can view broadcast_table',9,'view_broadcast_table'),
(37,'Can add companies_table',10,'add_companies_table'),
(38,'Can change companies_table',10,'change_companies_table'),
(39,'Can delete companies_table',10,'delete_companies_table'),
(40,'Can view companies_table',10,'view_companies_table'),
(41,'Can add complaints_table',11,'add_complaints_table'),
(42,'Can change complaints_table',11,'change_complaints_table'),
(43,'Can delete complaints_table',11,'delete_complaints_table'),
(44,'Can view complaints_table',11,'view_complaints_table'),
(45,'Can add login_table',12,'add_login_table'),
(46,'Can change login_table',12,'change_login_table'),
(47,'Can delete login_table',12,'delete_login_table'),
(48,'Can view login_table',12,'view_login_table'),
(49,'Can add notification_table',13,'add_notification_table'),
(50,'Can change notification_table',13,'change_notification_table'),
(51,'Can delete notification_table',13,'delete_notification_table'),
(52,'Can view notification_table',13,'view_notification_table'),
(53,'Can add pwd_officer_table',14,'add_pwd_officer_table'),
(54,'Can change pwd_officer_table',14,'change_pwd_officer_table'),
(55,'Can delete pwd_officer_table',14,'delete_pwd_officer_table'),
(56,'Can view pwd_officer_table',14,'view_pwd_officer_table'),
(57,'Can add report_company_table',15,'add_report_company_table'),
(58,'Can change report_company_table',15,'change_report_company_table'),
(59,'Can delete report_company_table',15,'delete_report_company_table'),
(60,'Can view report_company_table',15,'view_report_company_table'),
(61,'Can add user_table',16,'add_user_table'),
(62,'Can change user_table',16,'change_user_table'),
(63,'Can delete user_table',16,'delete_user_table'),
(64,'Can view user_table',16,'view_user_table'),
(65,'Can add support_complains_table',17,'add_support_complains_table'),
(66,'Can change support_complains_table',17,'change_support_complains_table'),
(67,'Can delete support_complains_table',17,'delete_support_complains_table'),
(68,'Can view support_complains_table',17,'view_support_complains_table'),
(69,'Can add requst_table',18,'add_requst_table'),
(70,'Can change requst_table',18,'change_requst_table'),
(71,'Can delete requst_table',18,'delete_requst_table'),
(72,'Can view requst_table',18,'view_requst_table'),
(73,'Can add report_pwd_table',19,'add_report_pwd_table'),
(74,'Can change report_pwd_table',19,'change_report_pwd_table'),
(75,'Can delete report_pwd_table',19,'delete_report_pwd_table'),
(76,'Can view report_pwd_table',19,'view_report_pwd_table'),
(77,'Can add rating_table',20,'add_rating_table'),
(78,'Can change rating_table',20,'change_rating_table'),
(79,'Can delete rating_table',20,'delete_rating_table'),
(80,'Can view rating_table',20,'view_rating_table'),
(81,'Can add assign_companies_table',21,'add_assign_companies_table'),
(82,'Can change assign_companies_table',21,'change_assign_companies_table'),
(83,'Can delete assign_companies_table',21,'delete_assign_companies_table'),
(84,'Can view assign_companies_table',21,'view_assign_companies_table');

/*Table structure for table `auth_user` */

DROP TABLE IF EXISTS `auth_user`;

CREATE TABLE `auth_user` (
  `id` int NOT NULL AUTO_INCREMENT,
  `password` varchar(128) NOT NULL,
  `last_login` datetime(6) DEFAULT NULL,
  `is_superuser` tinyint(1) NOT NULL,
  `username` varchar(150) NOT NULL,
  `first_name` varchar(150) NOT NULL,
  `last_name` varchar(150) NOT NULL,
  `email` varchar(254) NOT NULL,
  `is_staff` tinyint(1) NOT NULL,
  `is_active` tinyint(1) NOT NULL,
  `date_joined` datetime(6) NOT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `username` (`username`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

/*Data for the table `auth_user` */

/*Table structure for table `auth_user_groups` */

DROP TABLE IF EXISTS `auth_user_groups`;

CREATE TABLE `auth_user_groups` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `user_id` int NOT NULL,
  `group_id` int NOT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `auth_user_groups_user_id_group_id_94350c0c_uniq` (`user_id`,`group_id`),
  KEY `auth_user_groups_group_id_97559544_fk_auth_group_id` (`group_id`),
  CONSTRAINT `auth_user_groups_group_id_97559544_fk_auth_group_id` FOREIGN KEY (`group_id`) REFERENCES `auth_group` (`id`),
  CONSTRAINT `auth_user_groups_user_id_6a12ed8b_fk_auth_user_id` FOREIGN KEY (`user_id`) REFERENCES `auth_user` (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

/*Data for the table `auth_user_groups` */

/*Table structure for table `auth_user_user_permissions` */

DROP TABLE IF EXISTS `auth_user_user_permissions`;

CREATE TABLE `auth_user_user_permissions` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `user_id` int NOT NULL,
  `permission_id` int NOT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `auth_user_user_permissions_user_id_permission_id_14a6b632_uniq` (`user_id`,`permission_id`),
  KEY `auth_user_user_permi_permission_id_1fbb5f2c_fk_auth_perm` (`permission_id`),
  CONSTRAINT `auth_user_user_permi_permission_id_1fbb5f2c_fk_auth_perm` FOREIGN KEY (`permission_id`) REFERENCES `auth_permission` (`id`),
  CONSTRAINT `auth_user_user_permissions_user_id_a95ead1b_fk_auth_user_id` FOREIGN KEY (`user_id`) REFERENCES `auth_user` (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

/*Data for the table `auth_user_user_permissions` */

/*Table structure for table `django_admin_log` */

DROP TABLE IF EXISTS `django_admin_log`;

CREATE TABLE `django_admin_log` (
  `id` int NOT NULL AUTO_INCREMENT,
  `action_time` datetime(6) NOT NULL,
  `object_id` longtext,
  `object_repr` varchar(200) NOT NULL,
  `action_flag` smallint unsigned NOT NULL,
  `change_message` longtext NOT NULL,
  `content_type_id` int DEFAULT NULL,
  `user_id` int NOT NULL,
  PRIMARY KEY (`id`),
  KEY `django_admin_log_content_type_id_c4bce8eb_fk_django_co` (`content_type_id`),
  KEY `django_admin_log_user_id_c564eba6_fk_auth_user_id` (`user_id`),
  CONSTRAINT `django_admin_log_content_type_id_c4bce8eb_fk_django_co` FOREIGN KEY (`content_type_id`) REFERENCES `django_content_type` (`id`),
  CONSTRAINT `django_admin_log_user_id_c564eba6_fk_auth_user_id` FOREIGN KEY (`user_id`) REFERENCES `auth_user` (`id`),
  CONSTRAINT `django_admin_log_chk_1` CHECK ((`action_flag` >= 0))
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

/*Data for the table `django_admin_log` */

/*Table structure for table `django_content_type` */

DROP TABLE IF EXISTS `django_content_type`;

CREATE TABLE `django_content_type` (
  `id` int NOT NULL AUTO_INCREMENT,
  `app_label` varchar(100) NOT NULL,
  `model` varchar(100) NOT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `django_content_type_app_label_model_76bd3d3b_uniq` (`app_label`,`model`)
) ENGINE=InnoDB AUTO_INCREMENT=22 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

/*Data for the table `django_content_type` */

insert  into `django_content_type`(`id`,`app_label`,`model`) values 
(1,'admin','logentry'),
(3,'auth','group'),
(2,'auth','permission'),
(4,'auth','user'),
(5,'contenttypes','contenttype'),
(7,'rapp','alert_table'),
(21,'rapp','assign_companies_table'),
(8,'rapp','assign_pwd_table'),
(9,'rapp','broadcast_table'),
(10,'rapp','companies_table'),
(11,'rapp','complaints_table'),
(12,'rapp','login_table'),
(13,'rapp','notification_table'),
(14,'rapp','pwd_officer_table'),
(20,'rapp','rating_table'),
(15,'rapp','report_company_table'),
(19,'rapp','report_pwd_table'),
(18,'rapp','requst_table'),
(17,'rapp','support_complains_table'),
(16,'rapp','user_table'),
(6,'sessions','session');

/*Table structure for table `django_migrations` */

DROP TABLE IF EXISTS `django_migrations`;

CREATE TABLE `django_migrations` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `app` varchar(255) NOT NULL,
  `name` varchar(255) NOT NULL,
  `applied` datetime(6) NOT NULL,
  PRIMARY KEY (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=22 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

/*Data for the table `django_migrations` */

insert  into `django_migrations`(`id`,`app`,`name`,`applied`) values 
(1,'contenttypes','0001_initial','2023-12-29 10:53:50.484088'),
(2,'auth','0001_initial','2023-12-29 10:53:51.115380'),
(3,'admin','0001_initial','2023-12-29 10:53:51.301826'),
(4,'admin','0002_logentry_remove_auto_add','2023-12-29 10:53:51.307882'),
(5,'admin','0003_logentry_add_action_flag_choices','2023-12-29 10:53:51.321761'),
(6,'contenttypes','0002_remove_content_type_name','2023-12-29 10:53:51.433305'),
(7,'auth','0002_alter_permission_name_max_length','2023-12-29 10:53:51.504058'),
(8,'auth','0003_alter_user_email_max_length','2023-12-29 10:53:51.535726'),
(9,'auth','0004_alter_user_username_opts','2023-12-29 10:53:51.545338'),
(10,'auth','0005_alter_user_last_login_null','2023-12-29 10:53:51.624034'),
(11,'auth','0006_require_contenttypes_0002','2023-12-29 10:53:51.624034'),
(12,'auth','0007_alter_validators_add_error_messages','2023-12-29 10:53:51.639660'),
(13,'auth','0008_alter_user_username_max_length','2023-12-29 10:53:51.718417'),
(14,'auth','0009_alter_user_last_name_max_length','2023-12-29 10:53:51.797116'),
(15,'auth','0010_alter_group_name_max_length','2023-12-29 10:53:51.877744'),
(16,'auth','0011_update_proxy_permissions','2023-12-29 10:53:51.891275'),
(17,'auth','0012_alter_user_first_name_max_length','2023-12-29 10:53:51.977616'),
(18,'rapp','0001_initial','2023-12-29 10:53:53.409846'),
(19,'sessions','0001_initial','2023-12-29 10:53:53.443703'),
(20,'rapp','0002_user_table_address','2023-12-29 10:59:45.791579'),
(21,'rapp','0003_auto_20240305_1349','2024-03-05 08:20:03.485458');

/*Table structure for table `django_session` */

DROP TABLE IF EXISTS `django_session`;

CREATE TABLE `django_session` (
  `session_key` varchar(40) NOT NULL,
  `session_data` longtext NOT NULL,
  `expire_date` datetime(6) NOT NULL,
  PRIMARY KEY (`session_key`),
  KEY `django_session_expire_date_a5c62663` (`expire_date`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

/*Data for the table `django_session` */

insert  into `django_session`(`session_key`,`session_data`,`expire_date`) values 
('16r4wqxcj2v78krihc0arcx3m1fjlk9u','eyJsaWQiOjEwfQ:1rhXot:Pbs5LF-fSs-eQqIGVJQpAjd35adnkcorZSG9Ut2J53A','2024-03-19 16:39:11.022526'),
('2mvotfd3b5ystb6f7mguvhu3g8wza1kq','eyJsaWQiOjExLCJjbmFtZSI6Im1hciB0aG9tYSBjb2xsZWdlIn0:1rjbgL:1kcQLgunw8I5bJ6yXG2l76E63cKceLqTGUuuf6K4xSg','2024-03-25 09:10:53.681404'),
('7hgskebvggu2lzqipmni6aqq1379o20t','eyJsaWQiOjExLCJjbmFtZSI6ImNvbXAifQ:1rJszg:CwT5LSj4P_BCcYR3QdrhVDmGbrzc2Mxy6jSLokGR4v0','2024-01-14 10:24:32.037734'),
('bdh9qps15njh1ep35dso9t4jp7do3mxi','eyJsaWQiOjExLCJjbmFtZSI6ImNvbXAifQ:1rhbHK:BsZYMT1JFSHfEoiBuKeCE25vGxFYs53Zgbwkbt7dq7I','2024-03-19 20:20:46.216610'),
('hdbqgq34epg3n2lpdh1gclpiuuff92s8','eyJsaWQiOjExLCJjbmFtZSI6ImNvbXAiLCJyaWQiOjEsIkJpZCI6Mn0:1rPNj7:84ZR2Lq7ilfzBrgvGwx46ZHnVH7OdVZmULCZ45go5ro','2024-01-29 14:14:09.933037'),
('hvzyh7x17ni1pmbtql9ldfecn0vsff4j','eyJsaWQiOjExLCJjbmFtZSI6ImNvbXAifQ:1rJtXy:wwt98EA2tiDh4h1v2sjn-_p5mAJ8wez3QX4IHL39CVk','2024-01-14 10:59:58.391684'),
('ibg42gf60l258niap7y9z2jw7ecbmjcq','eyJsaWQiOjExLCJjbmFtZSI6Im1hciB0aG9tYSBjb2xsZWdlIiwiQmlkIjo1LCJyaWQiOjN9:1rnEal:hH0VfA_UeM19_iCWWvxfMc8KUx_3MiPwGOak3trsMs4','2024-04-04 09:20:07.918622'),
('izhk6rte5reuh2zlt05bpb42y4kl2jea','eyJsaWQiOjExLCJjbmFtZSI6ImNvbXAifQ:1rdlq6:U85MvtYLiH680H8RuUMxqxOt5sUOzGMxql6P_6A76G4','2024-03-09 06:48:50.670701'),
('nqv2ifszjhz2okgvra6yir77dtviq0tq','eyJsaWQiOjExLCJjbmFtZSI6Im1hciB0aG9tYSBjb2xsZWdlIiwiQmlkIjo3LCJSZXFpZCI6MywicmlkIjo2fQ:1rvVwJ:nJ3qby8yA2wUHBiddo1Z6Zi4cexjow4NNDejbfGc1nU','2024-04-27 05:28:35.096109'),
('pcw9zj7jjnqhnvl34ci11etukwpkn3qq','eyJsaWQiOjEwfQ:1rhR3b:AWiZu0V6UZp4ygXTHO8kBaisASgyYLolAxHHGOnXIh0','2024-03-19 09:25:55.957450');

/*Table structure for table `rapp_alert_table` */

DROP TABLE IF EXISTS `rapp_alert_table`;

CREATE TABLE `rapp_alert_table` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `alert` varchar(200) NOT NULL,
  `date` date NOT NULL,
  `time` time(6) NOT NULL,
  PRIMARY KEY (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

/*Data for the table `rapp_alert_table` */

/*Table structure for table `rapp_assign_companies_table` */

DROP TABLE IF EXISTS `rapp_assign_companies_table`;

CREATE TABLE `rapp_assign_companies_table` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `status` varchar(200) NOT NULL,
  `date` date NOT NULL,
  `REQUEST_id` bigint NOT NULL,
  PRIMARY KEY (`id`),
  KEY `rapp_assign_companie_REQUEST_id_736e0981_fk_rapp_requ` (`REQUEST_id`),
  CONSTRAINT `rapp_assign_companie_REQUEST_id_736e0981_fk_rapp_requ` FOREIGN KEY (`REQUEST_id`) REFERENCES `rapp_requst_table` (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=2 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

/*Data for the table `rapp_assign_companies_table` */

insert  into `rapp_assign_companies_table`(`id`,`status`,`date`,`REQUEST_id`) values 
(1,'not completed','2024-01-12',1);

/*Table structure for table `rapp_assign_pwd_table` */

DROP TABLE IF EXISTS `rapp_assign_pwd_table`;

CREATE TABLE `rapp_assign_pwd_table` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `date` date NOT NULL,
  `status` varchar(200) NOT NULL,
  `COMPLAINTS_id` bigint NOT NULL,
  `PWD_OFFICERS_id` bigint NOT NULL,
  PRIMARY KEY (`id`),
  KEY `rapp_assign_pwd_tabl_COMPLAINTS_id_3e44571a_fk_rapp_comp` (`COMPLAINTS_id`),
  KEY `rapp_assign_pwd_tabl_PWD_OFFICERS_id_e2c6ef00_fk_rapp_pwd_` (`PWD_OFFICERS_id`),
  CONSTRAINT `rapp_assign_pwd_tabl_COMPLAINTS_id_3e44571a_fk_rapp_comp` FOREIGN KEY (`COMPLAINTS_id`) REFERENCES `rapp_complaints_table` (`id`),
  CONSTRAINT `rapp_assign_pwd_tabl_PWD_OFFICERS_id_e2c6ef00_fk_rapp_pwd_` FOREIGN KEY (`PWD_OFFICERS_id`) REFERENCES `rapp_pwd_officer_table` (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=30 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

/*Data for the table `rapp_assign_pwd_table` */

insert  into `rapp_assign_pwd_table`(`id`,`date`,`status`,`COMPLAINTS_id`,`PWD_OFFICERS_id`) values 
(1,'2024-01-12','broadcasted',1,1),
(2,'2024-01-12','broadcasted',4,1),
(3,'2024-03-11','to_admin',14,1),
(4,'2024-03-11','broadcasted',15,1),
(5,'2024-03-13','pending',16,1),
(13,'2024-03-13','broadcasted',20,1),
(14,'2024-03-13','pending',20,2),
(15,'2024-03-13','broadcasted',21,1),
(19,'2024-03-21','pending',22,1),
(20,'2024-03-21','pending',23,1),
(21,'2024-03-21','pending',23,2),
(22,'2024-03-21','pending',24,1),
(23,'2024-03-21','pending',25,1),
(24,'2024-03-21','pending',25,2),
(25,'2024-03-21','pending',24,2),
(27,'2024-03-21','pending',27,1),
(28,'2024-03-21','pending',27,2);

/*Table structure for table `rapp_broadcast_table` */

DROP TABLE IF EXISTS `rapp_broadcast_table`;

CREATE TABLE `rapp_broadcast_table` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `date` date NOT NULL,
  `ASSIGN_PWD_id` bigint NOT NULL,
  PRIMARY KEY (`id`),
  KEY `rapp_broadcast_table_ASSIGN_PWD_id_6567b413_fk_rapp_assi` (`ASSIGN_PWD_id`),
  CONSTRAINT `rapp_broadcast_table_ASSIGN_PWD_id_6567b413_fk_rapp_assi` FOREIGN KEY (`ASSIGN_PWD_id`) REFERENCES `rapp_assign_pwd_table` (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=8 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

/*Data for the table `rapp_broadcast_table` */

insert  into `rapp_broadcast_table`(`id`,`date`,`ASSIGN_PWD_id`) values 
(1,'2024-01-12',1),
(2,'2024-01-15',1),
(3,'2024-03-20',15),
(4,'2024-03-20',13),
(5,'2024-03-21',4),
(6,'2024-04-13',2),
(7,'2024-04-13',1);

/*Table structure for table `rapp_companies_table` */

DROP TABLE IF EXISTS `rapp_companies_table`;

CREATE TABLE `rapp_companies_table` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `company_name` varchar(200) NOT NULL,
  `place` varchar(200) NOT NULL,
  `post` varchar(200) NOT NULL,
  `pin` bigint NOT NULL,
  `detail` varchar(200) NOT NULL,
  `contact_number` bigint NOT NULL,
  `email` varchar(200) NOT NULL,
  `proof` varchar(100) NOT NULL,
  `image` varchar(100) NOT NULL,
  `LOGIN_id` bigint NOT NULL,
  PRIMARY KEY (`id`),
  KEY `rapp_companies_table_LOGIN_id_7feefb69_fk_rapp_login_table_id` (`LOGIN_id`),
  CONSTRAINT `rapp_companies_table_LOGIN_id_7feefb69_fk_rapp_login_table_id` FOREIGN KEY (`LOGIN_id`) REFERENCES `rapp_login_table` (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=2 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

/*Data for the table `rapp_companies_table` */

insert  into `rapp_companies_table`(`id`,`company_name`,`place`,`post`,`pin`,`detail`,`contact_number`,`email`,`proof`,`image`,`LOGIN_id`) values 
(1,'mar thoma college','vdk','vdk',123456,'xfdcgvbhjnkml',9605793492,'YHGJFJJH@NHNB','20211213091418_IMG_0534_41UGJ9O.JPG','IMG_2934_IMB1jZz.jpg',11);

/*Table structure for table `rapp_complaints_table` */

DROP TABLE IF EXISTS `rapp_complaints_table`;

CREATE TABLE `rapp_complaints_table` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `complaints` varchar(200) NOT NULL,
  `replay` varchar(200) NOT NULL,
  `time` time(6) NOT NULL,
  `date` date NOT NULL,
  `photo` varchar(100) NOT NULL,
  `USER_id` bigint NOT NULL,
  `lat` double NOT NULL,
  `long` double NOT NULL,
  PRIMARY KEY (`id`),
  KEY `rapp_complaints_table_USER_id_ff0b5db0_fk_rapp_user_table_id` (`USER_id`),
  CONSTRAINT `rapp_complaints_table_USER_id_ff0b5db0_fk_rapp_user_table_id` FOREIGN KEY (`USER_id`) REFERENCES `rapp_user_table` (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=28 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

/*Data for the table `rapp_complaints_table` */

insert  into `rapp_complaints_table`(`id`,`complaints`,`replay`,`time`,`date`,`photo`,`USER_id`,`lat`,`long`) values 
(1,'ghjk','pending','00:00:22.000000','2023-12-31','Screenshot_2024-02-26-20-20-26-735_com.whatsapp.jpg',1,2,2),
(2,'Name','pending','10:54:15.430843','2023-12-31','Screenshot_2024-02-26-20-20-26-735_com.whatsapp.jpg',1,2,2),
(3,'Name','pending','10:54:52.124422','2023-12-31','IMG-20231230-WA0011.jpg',1,2,2),
(4,'tttt','pending','20:26:26.994078','2024-01-12','IMG-20240111-WA0027.jpg',1,2,2),
(5,'this is a complaint ','pending','14:18:41.824212','2024-02-27','Screenshot_2024-02-26-20-20-26-735_com.whatsapp.jpg',2,2,2),
(6,'gfff','pending','11:50:06.247884','2024-03-05','1657652975_road-1.jpg',1,2,2),
(7,'kkk','pending','11:50:36.406864','2024-03-05','road_DGEJYxg.jpg',1,2,2),
(8,'ffg','pending','12:52:57.654526','2024-03-05','IMG-20240304-WA0000.jpg',1,2,2),
(9,'cmpl','pending','14:09:01.744152','2024-03-05','IMG-20240304-WA0049_LTCSxva.jpg',1,11.2577673,75.7845399),
(10,'rrrrerrwee','pending','13:29:24.387158','2024-03-07','F_11250_vEohVho.jpeg',1,11.2577576,75.7845423),
(11,'aqaqaq','pending','12:38:21.250353','2024-03-10','F_11310_P2uiHx2.jpeg',1,11.2576413,75.7844899),
(12,'shhaiauwjsb','pending','11:40:04.093946','2024-03-11','F_11310_rZEESL1.jpeg',1,11.2577695,75.7845464),
(13,'shhaiauwjsb','pending','11:40:06.225513','2024-03-11','F_11310_ngjmwhE.jpeg',1,11.2577695,75.7845464),
(14,'new cmpl','pending','11:56:43.031213','2024-03-11','F_11240.jpeg',1,11.2577287,75.7845083),
(15,'new cmpl','pending','11:56:45.304269','2024-03-11','F_11240_YOzeRl5.jpeg',1,11.2577287,75.7845083),
(16,'new prblm','pending','14:50:37.255982','2024-03-13','F_11250_sAiNtRe.jpeg',1,11.2521638,76.2842964),
(20,'ydyd','pending','15:04:34.044446','2024-03-13','98988_eSRTfTy.jpeg',1,11.2521638,76.2842964),
(21,'ydyd','pending','15:04:36.342765','2024-03-13','98988_BQL7xQ1.jpeg',1,11.2521638,76.2842964),
(22,'this condition very bad','pending','13:44:22.390804','2024-03-21','F_11310_ngjmwhE_EpbJxrz.jpeg',1,11.33196942,76.27245978),
(23,'this condition very bad','pending','13:44:24.330792','2024-03-21','F_11310_ngjmwhE_N9NsgJm.jpeg',1,11.33196942,76.27245978),
(24,'hshsjajs','pending','14:56:31.536854','2024-03-21','F_11250_foKXU4M_4jOOncY.jpeg',1,11.3310087,76.272703),
(25,'hshsjajs','pending','14:56:32.387381','2024-03-21','F_11250_foKXU4M_jBhzWCB.jpeg',1,11.3310087,76.272703),
(27,'hshsjajs lh','pending','14:56:39.293010','2024-03-21','F_11250_foKXU4M_0l8iakf.jpeg',1,11.3310087,76.272703);

/*Table structure for table `rapp_login_table` */

DROP TABLE IF EXISTS `rapp_login_table`;

CREATE TABLE `rapp_login_table` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `username` varchar(100) NOT NULL,
  `password` varchar(100) NOT NULL,
  `type` varchar(200) NOT NULL,
  PRIMARY KEY (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=19 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

/*Data for the table `rapp_login_table` */

insert  into `rapp_login_table`(`id`,`username`,`password`,`type`) values 
(1,'admin','123','admin'),
(3,'user','123','user'),
(8,'amal','123','user'),
(10,'pwd','123','officer'),
(11,'comp','123','BLOCK'),
(13,'binsiya','123','user'),
(14,'hari3','123','user'),
(15,'Pwd2','123','officer'),
(17,'sin','123','user'),
(18,'bin','123','user');

/*Table structure for table `rapp_notification_table` */

DROP TABLE IF EXISTS `rapp_notification_table`;

CREATE TABLE `rapp_notification_table` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `notification` varchar(200) NOT NULL,
  `date` date NOT NULL,
  PRIMARY KEY (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

/*Data for the table `rapp_notification_table` */

/*Table structure for table `rapp_pwd_officer_table` */

DROP TABLE IF EXISTS `rapp_pwd_officer_table`;

CREATE TABLE `rapp_pwd_officer_table` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `officer_name` varchar(200) NOT NULL,
  `place` varchar(200) NOT NULL,
  `post` varchar(200) NOT NULL,
  `pin` bigint NOT NULL,
  `details` varchar(200) NOT NULL,
  `contact_number` bigint NOT NULL,
  `email` varchar(200) NOT NULL,
  `photo` varchar(100) NOT NULL,
  `LOGIN_id` bigint NOT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `email` (`email`),
  UNIQUE KEY `contact_number` (`contact_number`),
  KEY `rapp_pwd_officer_table_LOGIN_id_ef53f9d2_fk_rapp_login_table_id` (`LOGIN_id`),
  CONSTRAINT `rapp_pwd_officer_table_LOGIN_id_ef53f9d2_fk_rapp_login_table_id` FOREIGN KEY (`LOGIN_id`) REFERENCES `rapp_login_table` (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=5 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

/*Data for the table `rapp_pwd_officer_table` */

insert  into `rapp_pwd_officer_table`(`id`,`officer_name`,`place`,`post`,`pin`,`details`,`contact_number`,`email`,`photo`,`LOGIN_id`) values 
(1,'pwd','kozhikode','vdk    ',123458,'ha haa haaa haaaa',9638527410,'clcpwd@gmail.com','20211213091418_IMG_0534_41UGJ9O (1).JPG',10),
(2,'pwd Nilambur','Nilambur','nbr',679332,'ejbfvdiued',9605793492,'pwdnbr@gmail.com','IMG_2884_0VAXrwG.jpg',15);

/*Table structure for table `rapp_rating_table` */

DROP TABLE IF EXISTS `rapp_rating_table`;

CREATE TABLE `rapp_rating_table` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `rating` double NOT NULL,
  `date` date NOT NULL,
  `review` varchar(200) NOT NULL,
  `USER_id` bigint NOT NULL,
  PRIMARY KEY (`id`),
  KEY `rapp_rating_table_USER_id_ea846e37_fk_rapp_user_table_id` (`USER_id`),
  CONSTRAINT `rapp_rating_table_USER_id_ea846e37_fk_rapp_user_table_id` FOREIGN KEY (`USER_id`) REFERENCES `rapp_user_table` (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=13 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

/*Data for the table `rapp_rating_table` */

insert  into `rapp_rating_table`(`id`,`rating`,`date`,`review`,`USER_id`) values 
(5,5,'2023-12-30','nice',1),
(6,4.5,'2023-12-30','nice',1),
(7,3.5,'2023-12-31','',1),
(8,5,'2023-12-31','',1),
(9,5,'2023-12-31','frt',1),
(10,5,'2024-03-20','',1),
(11,4,'2024-03-21','good app',1),
(12,4.5,'2024-04-13','ffg',2);

/*Table structure for table `rapp_report_company_table` */

DROP TABLE IF EXISTS `rapp_report_company_table`;

CREATE TABLE `rapp_report_company_table` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `status` varchar(200) NOT NULL,
  `photo` varchar(100) NOT NULL,
  `date` date NOT NULL,
  `report` varchar(100) NOT NULL,
  `REQUEST_id` bigint NOT NULL,
  PRIMARY KEY (`id`),
  KEY `rapp_report_company__REQUEST_id_28e1cdc9_fk_rapp_requ` (`REQUEST_id`),
  CONSTRAINT `rapp_report_company__REQUEST_id_28e1cdc9_fk_rapp_requ` FOREIGN KEY (`REQUEST_id`) REFERENCES `rapp_requst_table` (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=3 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

/*Data for the table `rapp_report_company_table` */

insert  into `rapp_report_company_table`(`id`,`status`,`photo`,`date`,`report`,`REQUEST_id`) values 
(1,'completed','IMG-20231230-WA0011.jpg','2024-01-12','F_11240_YOzeRl5.jpeg',1),
(2,'completed','20211213091418_IMG_0534_41UGJ9O_hv6mKYs.JPG','2024-04-13','20211213091418_IMG_0534_41UGJ9O_r4k3aXO.JPG',3);

/*Table structure for table `rapp_report_pwd_table` */

DROP TABLE IF EXISTS `rapp_report_pwd_table`;

CREATE TABLE `rapp_report_pwd_table` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `status` varchar(200) NOT NULL,
  `date` date NOT NULL,
  `PWD_OFFICERS_id` bigint NOT NULL,
  `REPORT_COMPANY_id` bigint NOT NULL,
  PRIMARY KEY (`id`),
  KEY `rapp_report_pwd_tabl_PWD_OFFICERS_id_b92759d8_fk_rapp_pwd_` (`PWD_OFFICERS_id`),
  KEY `rapp_report_pwd_tabl_REPORT_COMPANY_id_4cf719f4_fk_rapp_repo` (`REPORT_COMPANY_id`),
  CONSTRAINT `rapp_report_pwd_tabl_PWD_OFFICERS_id_b92759d8_fk_rapp_pwd_` FOREIGN KEY (`PWD_OFFICERS_id`) REFERENCES `rapp_pwd_officer_table` (`id`),
  CONSTRAINT `rapp_report_pwd_tabl_REPORT_COMPANY_id_4cf719f4_fk_rapp_repo` FOREIGN KEY (`REPORT_COMPANY_id`) REFERENCES `rapp_report_company_table` (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=4 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

/*Data for the table `rapp_report_pwd_table` */

insert  into `rapp_report_pwd_table`(`id`,`status`,`date`,`PWD_OFFICERS_id`,`REPORT_COMPANY_id`) values 
(1,'pending','2024-01-15',1,1),
(2,'pending','2024-03-18',1,1),
(3,'pending','2024-03-21',1,1);

/*Table structure for table `rapp_requst_table` */

DROP TABLE IF EXISTS `rapp_requst_table`;

CREATE TABLE `rapp_requst_table` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `request` varchar(200) NOT NULL,
  `status` varchar(200) NOT NULL,
  `date` date NOT NULL,
  `BRODCAST_id` bigint NOT NULL,
  `COMPANIES_id` bigint NOT NULL,
  PRIMARY KEY (`id`),
  KEY `rapp_requst_table_BRODCAST_id_99fd754c_fk_rapp_broa` (`BRODCAST_id`),
  KEY `rapp_requst_table_COMPANIES_id_c54de316_fk_rapp_comp` (`COMPANIES_id`),
  CONSTRAINT `rapp_requst_table_BRODCAST_id_99fd754c_fk_rapp_broa` FOREIGN KEY (`BRODCAST_id`) REFERENCES `rapp_broadcast_table` (`id`),
  CONSTRAINT `rapp_requst_table_COMPANIES_id_c54de316_fk_rapp_comp` FOREIGN KEY (`COMPANIES_id`) REFERENCES `rapp_companies_table` (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=8 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

/*Data for the table `rapp_requst_table` */

insert  into `rapp_requst_table`(`id`,`request`,`status`,`date`,`BRODCAST_id`,`COMPANIES_id`) values 
(1,'bbb','assigned','2024-01-12',1,1),
(2,'yes','pending','2024-01-15',2,1),
(3,'i4ywuyer','assigned','2024-03-20',3,1),
(4,'skgg121','rejected','2024-03-20',4,1),
(5,'not interested','pending','2024-03-21',5,1),
(6,'1000','assigned','2024-04-13',6,1),
(7,'c\r\n','assigned','2024-04-13',7,1);

/*Table structure for table `rapp_support_complains_table` */

DROP TABLE IF EXISTS `rapp_support_complains_table`;

CREATE TABLE `rapp_support_complains_table` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `cmnts` varchar(200) NOT NULL,
  `date` date NOT NULL,
  `COMPLAINTS_id` bigint NOT NULL,
  `USER_id` bigint NOT NULL,
  PRIMARY KEY (`id`),
  KEY `rapp_support_complai_COMPLAINTS_id_8c77b4bb_fk_rapp_comp` (`COMPLAINTS_id`),
  KEY `rapp_support_complai_USER_id_ed2622f6_fk_rapp_user` (`USER_id`),
  CONSTRAINT `rapp_support_complai_COMPLAINTS_id_8c77b4bb_fk_rapp_comp` FOREIGN KEY (`COMPLAINTS_id`) REFERENCES `rapp_complaints_table` (`id`),
  CONSTRAINT `rapp_support_complai_USER_id_ed2622f6_fk_rapp_user` FOREIGN KEY (`USER_id`) REFERENCES `rapp_user_table` (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=17 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

/*Data for the table `rapp_support_complains_table` */

insert  into `rapp_support_complains_table`(`id`,`cmnts`,`date`,`COMPLAINTS_id`,`USER_id`) values 
(1,'1','2023-12-31',1,1),
(2,'1','2023-12-31',2,1),
(3,'1','2023-12-31',3,2),
(4,'1','2023-12-31',1,2),
(5,'1','2023-12-31',2,2),
(6,'1','2024-01-12',4,2),
(7,'1','2024-03-11',5,1),
(8,'1','2024-03-11',6,2),
(9,'1','2024-03-11',7,2),
(10,'1','2024-03-11',8,2),
(11,'1','2024-03-11',9,2),
(12,'1','2024-03-11',10,2),
(13,'1','2024-03-11',11,2),
(14,'1','2024-03-11',12,2),
(15,'1','2024-03-14',2,6),
(16,'1','2024-04-13',14,2);

/*Table structure for table `rapp_user_table` */

DROP TABLE IF EXISTS `rapp_user_table`;

CREATE TABLE `rapp_user_table` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `first_name` varchar(200) NOT NULL,
  `last_name` varchar(200) NOT NULL,
  `dob` date NOT NULL,
  `photo` varchar(100) NOT NULL,
  `gender` varchar(200) NOT NULL,
  `place` varchar(200) NOT NULL,
  `post` varchar(200) NOT NULL,
  `pin` bigint NOT NULL,
  `phone` bigint NOT NULL,
  `email` varchar(200) NOT NULL,
  `LOGIN_id` bigint NOT NULL,
  `address` varchar(200) NOT NULL,
  PRIMARY KEY (`id`),
  KEY `rapp_user_table_LOGIN_id_546b468e_fk_rapp_login_table_id` (`LOGIN_id`),
  CONSTRAINT `rapp_user_table_LOGIN_id_546b468e_fk_rapp_login_table_id` FOREIGN KEY (`LOGIN_id`) REFERENCES `rapp_login_table` (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=8 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

/*Data for the table `rapp_user_table` */

insert  into `rapp_user_table`(`id`,`first_name`,`last_name`,`dob`,`photo`,`gender`,`place`,`post`,`pin`,`phone`,`email`,`LOGIN_id`,`address`) values 
(1,'sinan','b h','2003-08-08','IMG-20240302-WA0037.jpg','Male','nbr','nbr',679332,9605793492,'sajusinan406@gmail.com',3,'ppm'),
(2,'Amal','Jahan','2003-07-21','IMG_20231231_222623_953.jpg','Male','nbr','nbr',366255,9605793492,'sjjaha@123',8,'nbr'),
(6,'shhe','u3h3u','2003-03-20','IMG-20240313-WA0059.jpg','Male','heehehhehehe','ebhehe',737372,9605793492,'sajusinan406@gmail.com',17,'ehheeh');

/*!40101 SET SQL_MODE=@OLD_SQL_MODE */;
/*!40014 SET FOREIGN_KEY_CHECKS=@OLD_FOREIGN_KEY_CHECKS */;
/*!40014 SET UNIQUE_CHECKS=@OLD_UNIQUE_CHECKS */;
/*!40111 SET SQL_NOTES=@OLD_SQL_NOTES */;
