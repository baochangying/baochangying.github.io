import re


def remove_liquid_comments(text):
    """Exclude Jekyll-only comment blocks from the GitHub profile."""
    return re.sub(
        r'{%-?\s*comment\s*-?%}.*?{%-?\s*endcomment\s*-?%}',
        '', text, flags=re.DOTALL,
    ).strip()


if __name__ == '__main__':
    _header = "### Hi there, I'm [Yue Sun (孙越 in Chinese)](https://onlyhub.cn/)! 👋."
    base_dir = '../_pages/includes/'
    _intro = remove_liquid_comments(open(f'{base_dir}/intro.md').read())
    # _homepage = open(f'{base_dir}/homepage.md').read().strip()
    # _pub = open(f'{base_dir}/pub_short.md').read().strip()
    _news = open(f'{base_dir}/news.md').read().strip()
    with open('README.md', 'w') as f:
        # f.write(_header)
        # f.write('\n\n')
        f.write(_intro)
        f.write('\n\n')
        f.write('Welcome to refer to my news and the full publication list at [my personal homepage](https://onlyhub.cn/#-publications).')
        f.write('\n')
        f.write('\n\n##')
        # f.write(_homepage)
        # f.write('\n\n##')
        # f.write(_news)
        # f.write('\n\n##')
        # f.write(_pub)
