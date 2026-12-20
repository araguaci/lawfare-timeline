# frozen_string_literal: true

# Splits /timeline/ by year: one page per year (/timeline/2026/) and a single
# page for the sparse early years (/timeline/ate-2002/). The /timeline/ tab
# becomes the index. Runs after Duplicatas, so duplicate fichas stay out.
module Lawfare
  class TimelineYears < Jekyll::Generator
    safe true
    priority :low

    BASE = "/timeline/"
    LAST_GROUPED_YEAR = 2002

    def generate(site)
      tab = site.collections["tabs"]&.docs&.find { |d| d.url == BASE }
      return if tab.nil?

      posts = site.posts.docs.sort.reverse
      groups = posts.group_by { |d| d.date.year > LAST_GROUPED_YEAR ? d.date.year.to_s : nil }
      # The grouped page goes last, whatever the order of the posts.
      old = groups.delete(nil)
      groups[nil] = old if old

      entries = groups.map do |year, docs|
        {
          "label" => year || "Até #{LAST_GROUPED_YEAR}",
          "url"   => "#{BASE}#{year || "ate-#{LAST_GROUPED_YEAR}"}/",
          "count" => docs.size
        }
      end

      tab.data["timeline_years"] = entries
      tab.data["timeline_total"] = posts.size

      groups.each_value.with_index do |docs, i|
        newer = i.zero? ? nil : entries[i - 1]
        site.pages << year_page(site, entries[i], docs, newer, entries[i + 1])
      end
    end

    private

    def year_page(site, entry, docs, newer, older)
      page = Jekyll::PageWithoutAFile.new(site, site.source, entry["url"], "index.html")
      page.content = ""
      page.data.merge!(
        "layout"         => "archives",
        "title"          => "Linha do Tempo: #{entry['label']}",
        "description"    => "#{docs.size} registros da linha do tempo: #{entry['label']}.",
        "timeline_posts" => docs,
        "timeline_newer" => newer,
        "timeline_older" => older
      )
      page
    end
  end
end
