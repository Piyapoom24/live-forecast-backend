"""Spread (layout) definitions. Add new spreads here — no DB change needed."""

SPREADS = {
    'single': {
        'name': 'ไพ่ใบเดียว',
        'description': 'คำตอบสั้น ๆ ตรงประเด็นสำหรับคำถามเดียว',
        'positions': ['คำตอบ'],
    },
    'three': {
        'name': 'อดีต · ปัจจุบัน · อนาคต',
        'description': 'ดูที่มา สถานการณ์ตอนนี้ และแนวโน้มที่จะเกิดขึ้น',
        'positions': ['อดีต', 'ปัจจุบัน', 'อนาคต'],
    },
    'advice': {
        'name': 'สถานการณ์ · อุปสรรค · คำแนะนำ',
        'description': 'เหมาะกับการหาทางออกของปัญหาที่กำลังเจอ',
        'positions': ['สถานการณ์', 'อุปสรรค', 'คำแนะนำ'],
    },
    'love': {
        'name': 'ความรัก',
        'description': 'มุมมองของคุณ ของอีกฝ่าย และทิศทางความสัมพันธ์',
        'positions': ['ตัวคุณ', 'อีกฝ่าย', 'ความสัมพันธ์', 'แนวโน้ม'],
    },
}

# Probability that a drawn card comes out reversed.
REVERSED_CHANCE = 0.3
