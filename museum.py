"""Keep the Met's ordered role and attribution qualifiers together."""
def label(credits):
    parts=[]
    for item in credits:
        value=' '.join(t for t in (item['prefix'],item['name'],item['suffix']) if t).replace(' ,',',')
        role=item['role']
        if role=='Former Attribution':
            value='Previously attributed to '+value
        elif role=='Source':
            value='Listed as a source by the museum: '+value
        else:
            value=role+': '+value
        parts.append(value.rstrip('.')+'.')
    return ' '.join(parts)
