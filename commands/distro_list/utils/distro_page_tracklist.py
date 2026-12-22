from mediawiki.mediawiki_parse import get_section_from_page, read_table_topcaption

def get_tracklist_from_page(page_text):
    track_section = get_section_from_page(page_text, "Tracks")
    track_listing: list[dict] = read_table_topcaption(track_section, caption="Track Listing")
    if track_listing is None:
        raise RuntimeWarning("Not able to read distribution page for Track Listing table.")

    return track_listing