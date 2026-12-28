
library(ggplot2)

ci <- read.csv("results/wilson_python_vs_r.csv")

ci$label <- paste0(ci$item, "  (", ci$x, "/", ci$n, ")")
ci$label <- reorder(ci$label, ci$percent)
ci$theme <- factor(ci$theme, levels = c("Domestic", "Outside the home", "Leisure"))

figure <- ggplot(ci, aes(y = label)) +
  geom_linerange(aes(xmin = low_r, xmax = high_r), colour = "#257de0", linewidth = 0.9) +
  geom_point(aes(x = percent), colour = "#257de0", size = 3) +
  facet_grid(rows = vars(theme), scales = "free_y", space = "free_y") +
  scale_x_continuous(limits = c(0, 100), breaks = seq(0, 100, 20)) +
  labs(title = "The same 95% intervals, computed in R",
       subtitle = "Dot = percentage, line = 95% Wilson interval from prop.test()",
       x = "Percent of patients who answered", y = NULL) +
  theme_minimal(base_size = 11) +
  theme(panel.grid.major.y = element_blank(), panel.grid.minor = element_blank(),
        plot.title.position = "plot", plot.title = element_text(face = "bold"))

ggsave("results/fig3_wilson_intervals_R.png", figure, width = 9, height = 7.4, dpi = 200, bg = "white")
