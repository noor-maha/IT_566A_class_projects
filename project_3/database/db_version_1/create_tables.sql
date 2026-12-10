SET SQL_MODE = "NO_AUTO_VALUE_ON_ZERO";
START TRANSACTION;
SET time_zone = "+00:00";

/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!40101 SET NAMES utf8mb4 */;

USE `expenses`;

-- 

--
-- Table structure for table `categories`
--

CREATE TABLE IF NOT EXISTS `categories` (
    `id` int UNSIGNED NOT NULL AUTO_INCREMENT,
    `category` varchar(100) NOT NULL,
    PRIMARY KEY (`id`),
    UNIQUE KEY (`category`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- 

--
-- Table structure for table `expenses`
--

CREATE TABLE IF NOT EXISTS `expenses` (
    `id` int UNSIGNED NOT NULL AUTO_INCREMENT,
    `fk_category` int UNSIGNED NOT NULL,
    `date` date NOT NULL,
    `amount` decimal(25,2) NOT NULL,
    PRIMARY KEY (`id`),
    KEY `fk_category` (`fk_category`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

--
-- RELATIONSHIPS FOR TABLE `expenses`:
--   `fk_category`
--       `categories` -> `id`
--

--
-- Constraints for table `expenses`
--

ALTER TABLE `expenses`
    ADD CONSTRAINT `fk_expense_category` FOREIGN KEY (`fk_category`)
    REFERENCES `categories` (`id`) ON DELETE RESTRICT ON UPDATE RESTRICT;

COMMIT;

/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;