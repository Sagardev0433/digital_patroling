-- phpMyAdmin SQL Dump
-- version 4.5.1
-- http://www.phpmyadmin.net
--
-- Host: 127.0.0.1
-- Generation Time: Jun 01, 2019 at 03:45 PM
-- Server version: 10.1.10-MariaDB
-- PHP Version: 7.0.4

SET SQL_MODE = "NO_AUTO_VALUE_ON_ZERO";
SET time_zone = "+00:00";


/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!40101 SET NAMES utf8mb4 */;

--
-- Database: `py_patrol`
--

-- --------------------------------------------------------

--
-- Table structure for table `admin`
--

CREATE TABLE `admin` (
  `username` varchar(20) NOT NULL,
  `password` varchar(20) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=latin1;

--
-- Dumping data for table `admin`
--

INSERT INTO `admin` (`username`, `password`) VALUES
('admin', 'admin123');

-- --------------------------------------------------------

--
-- Table structure for table `notification`
--

CREATE TABLE `notification` (
  `id` int(5) NOT NULL,
  `title` varchar(20) NOT NULL,
  `content` varchar(100) NOT NULL,
  `reciever` varchar(30) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=latin1;

--
-- Dumping data for table `notification`
--

INSERT INTO `notification` (`id`, `title`, `content`, `reciever`) VALUES
(1, 'Check all vehicles', 'Information is available for respective stations', 'high-low'),
(2, 'Beware of inspection', 'Inspection date is due please be alert', 'high');

-- --------------------------------------------------------

--
-- Table structure for table `register`
--

CREATE TABLE `register` (
  `id` int(10) NOT NULL,
  `name` varchar(30) NOT NULL,
  `station` varchar(30) NOT NULL,
  `designation` varchar(30) NOT NULL,
  `username` varchar(30) NOT NULL,
  `password` varchar(30) NOT NULL,
  `type` varchar(20) NOT NULL,
  `email` varchar(30) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=latin1;

--
-- Dumping data for table `register`
--

INSERT INTO `register` (`id`, `name`, `station`, `designation`, `username`, `password`, `type`, `email`) VALUES
(1, 'Ramesh Prasad  P', 'Thalassery', 'DYSP', 'ramesh', '123456', 'high', 'ram@gmail.com'),
(2, 'Surendran Ram', 'Thalassery', 'SI', 'surendran', '123123', 'low', 'sur@gmail.com'),
(3, 'Kumar NAmbiar', 'Thrissur', 'DYSP', 'kumar', '123123', 'high', 'kumark@gmail.com');

-- --------------------------------------------------------

--
-- Table structure for table `rules`
--

CREATE TABLE `rules` (
  `id` int(10) NOT NULL,
  `rule` varchar(50) NOT NULL,
  `about` varchar(100) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=latin1;

--
-- Dumping data for table `rules`
--

INSERT INTO `rules` (`id`, `rule`, `about`) VALUES
(3, 'MVD 120 A', 'No headlight'),
(4, 'MVD 21 C', 'Drunk And Drive'),
(5, 'MVD 31 A', 'No Seatbelt'),
(6, 'MVD RC 234', 'Illegal Modification');

-- --------------------------------------------------------

--
-- Table structure for table `scan`
--

CREATE TABLE `scan` (
  `id` int(10) NOT NULL,
  `no` varchar(20) NOT NULL,
  `owner` varchar(30) NOT NULL,
  `offense` varchar(100) NOT NULL,
  `officer` varchar(20) NOT NULL,
  `status` varchar(10) NOT NULL,
  `date` timestamp NOT NULL DEFAULT CURRENT_TIMESTAMP,
  `plate_image` varchar(30) NOT NULL,
  `vtype` varchar(20) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=latin1;

--
-- Dumping data for table `scan`
--

INSERT INTO `scan` (`id`, `no`, `owner`, `offense`, `officer`, `status`, `date`, `plate_image`, `vtype`) VALUES
(1, 'KL58H9196', 'dasda', 'MVD 120', 'ramesh', 'PAID', '2019-06-01 09:58:57', '741_img1.png', 'high'),
(2, 'KL14A3636', 'Rajaneesh LP', 'MVD 120 : No Seat Belt', 'surendran', 'PAID', '2019-06-01 11:27:35', '298_img4.png', 'high');

-- --------------------------------------------------------

--
-- Table structure for table `vehicles`
--

CREATE TABLE `vehicles` (
  `id` int(10) NOT NULL,
  `rc` varchar(30) NOT NULL,
  `reg` varchar(30) NOT NULL,
  `type` varchar(30) NOT NULL,
  `insure` varchar(10) NOT NULL,
  `tax` varchar(10) NOT NULL,
  `ref` varchar(20) NOT NULL,
  `remarks` varchar(50) NOT NULL,
  `owner` varchar(30) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=latin1;

--
-- Dumping data for table `vehicles`
--

INSERT INTO `vehicles` (`id`, `rc`, `reg`, `type`, `insure`, `tax`, `ref`, `remarks`, `owner`) VALUES
(1, 'sads', 'sadsa', 'dsad', 'dsad', 'sadsa', 'dsadsad', 'asdsad', 'dsadsa'),
(2, 'PR3256', 'KL586263', 'LMV', 'yes', 'yes', 'no', 'New Vehicle', 'Prajith MK');

--
-- Indexes for dumped tables
--

--
-- Indexes for table `notification`
--
ALTER TABLE `notification`
  ADD PRIMARY KEY (`id`);

--
-- Indexes for table `register`
--
ALTER TABLE `register`
  ADD PRIMARY KEY (`id`);

--
-- Indexes for table `rules`
--
ALTER TABLE `rules`
  ADD PRIMARY KEY (`id`);

--
-- Indexes for table `scan`
--
ALTER TABLE `scan`
  ADD PRIMARY KEY (`id`);

--
-- Indexes for table `vehicles`
--
ALTER TABLE `vehicles`
  ADD PRIMARY KEY (`id`);

--
-- AUTO_INCREMENT for dumped tables
--

--
-- AUTO_INCREMENT for table `notification`
--
ALTER TABLE `notification`
  MODIFY `id` int(5) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=3;
--
-- AUTO_INCREMENT for table `register`
--
ALTER TABLE `register`
  MODIFY `id` int(10) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=4;
--
-- AUTO_INCREMENT for table `rules`
--
ALTER TABLE `rules`
  MODIFY `id` int(10) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=7;
--
-- AUTO_INCREMENT for table `scan`
--
ALTER TABLE `scan`
  MODIFY `id` int(10) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=3;
--
-- AUTO_INCREMENT for table `vehicles`
--
ALTER TABLE `vehicles`
  MODIFY `id` int(10) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=3;
/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
