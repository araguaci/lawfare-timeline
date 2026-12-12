# frozen_string_literal: true

# Duplicate fichas (METHODOLOGY §9, Candeia audit phase 5).
# A post whose front matter has `duplicata_de: <id>` and
# `original: <relative path of the original post>` is removed from
# site.posts before any other generator runs, so it drops out of listings,
# tags, categories, archives, search.json, feed and sitemap. When its URL
# differs from the original's, a redirect page is written at its URL.
module Lawfare
  class Duplicatas < Jekyll::Generator
    safe true
    priority :highest

    def generate(site)
      posts = site.posts.docs
      dups = posts.select { |d| d.data["duplicata_de"] }
      return if dups.empty?

      by_path = posts.to_h { |d| [d.relative_path.tr("\\", "/"), d] }
      dups.each do |dup|
        orig = by_path[dup.data["original"].to_s]
        if orig.nil? || orig.equal?(dup)
          Jekyll.logger.warn "Duplicatas:", "#{dup.relative_path}: original não encontrado, post mantido"
          next
        end
        posts.delete(dup)
        next if dup.url == orig.url

        site.pages << redirect_page(site, dup.url, "#{site.config['baseurl']}#{orig.url}")
      end
    end

    private

    def redirect_page(site, from, to)
      page = Jekyll::PageWithoutAFile.new(site, site.source, from, "index.html")
      page.data["layout"] = nil
      page.data["sitemap"] = false
      page.content = <<~HTML
        <!DOCTYPE html>
        <html lang="pt-BR"><head><meta charset="utf-8">
        <title>Redirecionando…</title>
        <link rel="canonical" href="#{to}">
        <meta name="robots" content="noindex">
        <meta http-equiv="refresh" content="0; url=#{to}">
        </head><body><a href="#{to}">Esta ficha é duplicata. Ir para a ficha original.</a></body></html>
      HTML
      page
    end
  end
end
