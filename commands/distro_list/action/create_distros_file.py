from commands.distro_list.utils import distro_page_tracklist as distro_page
from common_utils.file_writer import write_csv_file
from mediawiki.mediawiki_parse import read_wikilink
from mediawiki.mediawiki_read import read_text
from tockdomio import tockdomread

def create_trackdistro_file(file, page_name):
    tockdom_response = tockdomread.get_page_text_by_name(page_name)
    page_text:str = tockdom_response["revisions"][0]["slots"]["main"]["content"]
    raw_track_listing = distro_page.get_tracklist_from_page(page_text)

    track_listing = []
    for track in raw_track_listing:
        track_page_name = read_wikilink(read_text(track["Track"]).wikilinks[0])[0]
        track_listing.append({"page_name": track_page_name,
                              "version": track["Version"],
                              "distro_text": f"[[{page_name}]]"})

    write_csv_file(file, track_listing)