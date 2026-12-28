

python <- read.csv("results/wilson_python.csv")

python$low_r  <- NA
python$high_r <- NA

for (i in seq_len(nrow(python))) {

  test <- prop.test(python$x[i], python$n[i], correct = FALSE)
  python$low_r[i]  <- round(100 * test$conf.int[1], 4)
  python$high_r[i] <- round(100 * test$conf.int[2], 4)
}

python$max_difference <- round(pmax(abs(python$low_python  - python$low_r),
                                    abs(python$high_python - python$high_r)), 4)

write.csv(python, "results/wilson_python_vs_r.csv", row.names = FALSE)

print(python[, c("item", "x", "n", "low_python", "low_r", "high_python", "high_r", "max_difference")])
cat("\nLargest difference (percentage points):", max(python$max_difference), "\n")
