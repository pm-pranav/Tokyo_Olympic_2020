from db_connection import get_connection

def create_tables():
    conn = get_connection()
    cursor = conn.cursor()
    
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS athletes (
        name VARCHAR(20),
        athlete_id INT PRIMARY KEY,
        gender VARCHAR(10),
        birth_date DATE,
        country VARCHAR(30),
        country_code VARCHAR(3),
        discipline VARCHAR(30),
        discipline_code VARCHAR(3)
    );
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS coaches (
        name VARCHAR(20),
        gender VARCHAR(10),
        birth_date DATE,
        country_code VARCHAR(3),
        discipline VARCHAR(20),
        function_name VARCHAR(20)
    );
    """)

    cursor.execute("""
    DROP TABLE IF EXISTS medal_type;
    CREATE TABLE medal_type (
        medal_type VARCHAR(20),
        medal_code INT,
        athlete_name VARCHAR(50),
        athlete_id INT,
        athlete_sex VARCHAR(10),
        country_code VARCHAR(3),
        discipline_code VARCHAR(5),
        event VARCHAR(100),
        country VARCHAR(50),
        discipline VARCHAR(50),
        FOREIGN KEY (athlete_id) REFERENCES athletes(athlete_id)
    );
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS medals_total (
        Rank_id INT,
        Country_Code VARCHAR(3),
        Gold_Medal INT,
        Silver_Medal INT,
        Bronze_Medal INT,
        total INT,
        Country VARCHAR(25)
    );
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS technical_officials (
        name VARCHAR(50),
        gender VARCHAR(10),
        birth_date DATE,
        country VARCHAR(15),
        discipline VARCHAR(15),
        function_name VARCHAR(25)
    );
    """)

    conn.commit()
    cursor.close()
    conn.close()
    print("All tables created successfully.")