import os
import unittest
from decimal import Decimal
from dao.report_service import ReportService
from util.db_connection import DBConnection

@unittest.skipUnless(os.getenv('RUN_SAMPLE_DB_TESTS')=='1','Requires unchanged sample database')
class TestSampleReports(unittest.TestCase):
    def tearDown(self):
        DBConnection.close_connection()
    def test_r1(self):
        rows=ReportService().get_station_utilisation()
        self.assertEqual(len(rows),5)
        self.assertTrue(all(r[6]==Decimal('0.89') for r in rows))
    def test_r2(self):
        rows=ReportService().get_revenue_per_city()
        self.assertEqual(sum(r[2] for r in rows),Decimal('3481.00'))
    def test_r3(self):
        rows=ReportService().get_driver_energy_ranking()
        self.assertEqual(sum(r[3] for r in rows),Decimal('279.000'))
