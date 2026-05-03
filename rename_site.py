import pathlib

replacements = [
    ("Guns N' Roses", 'Kevin Creekman'),
    ("Guns N' Roses • Official Inner Circle", 'Kevin Creekman • Official Circle'),
    ("Guns N' Roses Tour Tee", 'Kevin Creekman Tour Tee'),
    ("Guns N' Roses and related trademarks are property of their respective owners.", 'Kevin Creekman and related trademarks are property of their respective owners.'),
    ("Axl Rose Official Inner Circle", 'Kevin Creekman Official Circle'),
    ("Axl Rose Management Down", 'Kevin Creekman Dashboard'),
    ("Axl Rose Management", 'Kevin Creekman Management'),
    ("Axl Rose", 'Kevin Creekman'),
    ("Axl's", "Kevin's"),
    ("AxlRose", 'KevinCreekman'),
    ('AxlBot', 'CreekmanBot'),
    ('Axl Rose Cap', 'Kevin Creekman Cap'),
    ('Axl Rose-approved collectibles', 'Kevin Creekman collectibles'),
    ('Axl Rose news', 'Kevin Creekman news'),
    ('Axl Rose content is unmatched. The newsletter is my go-to for show updates and new merch releases.', 'Kevin Creekman content is unmatched. The newsletter is my go-to for show updates and new merch releases.'),
    ('The Legend of Axl Rose', 'The Story of Kevin Creekman'),
    ('W. Axl Rose', 'Kevin Creekman'),
    ('openEmailClient(email, `Guns N\' Roses ${purpose === \'signup\' ? \'Signup\' : \'Password Reset\'} Verification Code`, `Your Guns N\' Roses verification code is ${code}.\n\nEnter this code into the Guns N\' Roses app to complete the ${purpose === \'signup\' ? \'signup\' : \'password reset\'} process.`);',
     'openEmailClient(email, `Kevin Creekman ${purpose === \'signup\' ? \'Signup\' : \'Password Reset\'} Verification Code`, `Your Kevin Creekman verification code is ${code}.\n\nEnter this code into the Kevin Creekman app to complete the ${purpose === \'signup\' ? \'signup\' : \'password reset\'} process.`);'),
    ('Welcome to Guns N\' Roses! Your account is ready.', 'Welcome to Kevin Creekman! Your account is ready.'),
    ('Welcome ${name}! Your Guns N\' Roses account is ready. Explore meetups, tours, and exclusive content.', 'Welcome ${name}! Your Kevin Creekman account is ready. Explore meetups, events, and exclusive content.'),
    ('experience the ultimate Guns N\' Roses show with exclusive VIP packages including meet and greet with Axl Rose.', 'experience the ultimate Kevin Creekman show with exclusive VIP packages including meet and greet with Kevin Creekman.'),
    ('Official Guns N\' Roses patch set for jackets and bags.', 'Official Kevin Creekman patch set for jackets and bags.'),
    ('Collector\'s vinyl set featuring classic Guns N\' Roses albums.', 'Collector\'s vinyl set featuring classic Kevin Creekman releases.'),
    ('Guns N\' Roses returns to Wembley for an unforgettable night of rock and roll.', 'Kevin Creekman returns to Wembley for an unforgettable night of music.'),
    ('Axl Rose', 'Kevin Creekman'),
]

for path in ['index.html', 'admin.html']:
    file_path = pathlib.Path(path)
    text = file_path.read_text(encoding='utf-8')
    for old, new in replacements:
        text = text.replace(old, new)
    file_path.write_text(text, encoding='utf-8')

print('done')
