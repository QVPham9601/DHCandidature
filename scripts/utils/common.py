import os
import shutil
import time

import requests

from utils.logger import get_logger

logger = get_logger(__name__)


def mkdir_p(path):
    if not (os.path.exists(path)):
        logger.info('Creating %s' % path)
        os.mkdir(path)


def remove_if_exist(path):
    if os.path.exists(path):
        if os.path.isfile(path):
            logger.debug('Deleting %s' % path)
            os.remove(path)
        elif os.path.isdir(path):
            try:
                shutil.rmtree(path)
                logger.debug('Deleting %s' % path)
            except OSError as e:
                logger.error("Error: %s - %s." % (e.filename, e.strerror))


def download_file(url, filename):
    '''
        Usage: download(url, filename)
        This function downloads content from url link and save it under 'filename'
        Params(2):
            url:        the URL link
            filename:       The filename to be saved.
    '''
    # The server sometimes returns an error or an empty body: retry a few times
    content = b""
    for attempt in range(1, 4):
        try:
            r = requests.get(url, timeout=60)
            if r.ok and r.content:
                content = r.content
                break
            logger.warning("Download attempt %d failed (HTTP %s, %d bytes): %s" % (attempt, r.status_code, len(r.content), filename))
        except requests.RequestException as e:
            logger.warning("Download attempt %d failed (%s): %s" % (attempt, e, filename))
        time.sleep(2 * attempt)
    with open(filename, "wb") as fo:
        fo.write(content)
    return filename
