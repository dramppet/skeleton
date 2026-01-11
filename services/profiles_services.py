from data.database import read_query,query_count
from data.models import Profile,FavouriteCategory,ProfileDetails

def get_all(country_code = None):
    sql = 'SELECT * FROM profiles'
    params = ()
    
    if country_code:
        sql += " WHERE country_code LIKE CONCAT('%', ?, '%')"
        params = (country_code,)

        
    rows = read_query(sql, params)
    return [Profile.from_query_result(*p) for p in rows]

def get_by_id(profile_id: int):
    row = read_query('SELECT id, ip_address, country_code FROM profiles WHERE id = ?', (profile_id,))
    if not row:
        return None

    profile = Profile.from_query_result(*row[0])

    fav_rows = read_query('''
        SELECT c.id, c.name, i.relevance
        FROM interests i
        JOIN categories c ON c.id = i.category_id
        WHERE i.profile_id = ?
        ORDER BY i.relevance DESC
    ''', (profile_id,))

    favourites = [FavouriteCategory.from_query_result(*r) for r in fav_rows]

    return ProfileDetails(
        id=profile.id,
        ip_address=profile.ip_address,
        country_code=profile.country_code,
        favourite_categories=favourites
    )

def id_exists(profile_id: int):
    return query_count('SELECT COUNT(*) from profiles WHERE id = ?', (profile_id,)) > 0


def ip_exists(ip_address: str):
    return query_count('SELECT COUNT(*) from profiles WHERE ip_address = ?', (ip_address,)) > 0


def get_id_by_ip(ip_address: str):
    row = read_query('SELECT id FROM profiles WHERE ip_address = ?', (ip_address,))
    return row[0][0] if row else None

def get_country_codes():
    rows = read_query('SELECT DISTINCT country_code FROM profiles ORDER BY country_code')
    return [r[0] for r in rows]