from ml.extraction_guards import source_guards


def test_missing_facts_not_invented_for_month_only_announcement():
    event = {'date_start':'2027-01-01','date_end':None,'time_start':'09:00',
             'venue':'Онлайн-площадка','price':None}
    actual = source_guards(event,'Январская консультация. Онлайн, детали позже.','2026-12-10')
    assert actual['date_start'] is actual['time_start'] is actual['venue'] is None
    assert event['date_start'] == '2027-01-01'


def test_weekday_is_calculated_and_free_price_is_zero():
    event = {'date_start':'2026-12-10','time_start':'17:00','price':None}
    actual = source_guards(event,'В пятницу в 17:00 бесплатный семинар.','2026-12-10')
    assert actual['date_start'] == '2026-12-11'
    assert actual['price'] == 0


def test_explicit_year_and_conditional_free_admission():
    event = {'date_start':None,'time_start':None,'price':700}
    actual = source_guards(event,'12 января 2028 в 15:00. Цена 700, бесплатно для детей.','2026-12-10')
    assert actual['date_start'] == '2028-01-12'
    assert actual['price'] == 700


def test_conflicting_registration_is_not_selected():
    event = {'registration':'https://other.invalid','price':None}
    actual = source_guards(event,'Запись https://one.invalid. Замени ссылку на https://other.invalid.','2026-12-10')
    assert actual['registration'] is None


def test_tomorrow_and_date_ranges_are_not_overwritten_with_single_day():
    event = {'date_start':'2026-12-10','date_end':'2026-12-15','time_start':None}
    assert source_guards(event,'Завтра в 17:00','2026-12-10')['date_start'] == '2026-12-11'
    actual = source_guards(event,'Семинар 10–15 декабря 2026','2026-12-10')
    assert actual['date_start'] == '2026-12-10'
    assert actual['date_end'] == '2026-12-15'
