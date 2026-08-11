#include <cstdio>
#include <cstdlib>
#include <fstream>
#include <iostream>
#include <sstream>
#include <string>
#include <vector>

// colstat: per-column statistics for a CSV. The first row is headers; a
// column counts as numeric when every non-empty cell parses as a number.
// Output is one TSV row per numeric column: name, count, min, max, mean.
// Reads a file when given one argument, stdin otherwise. No quoted-comma
// support; this is for machine-written CSVs.

static std::vector<std::string> splitCsv(const std::string& line) {
    std::vector<std::string> out;
    std::string cell;
    std::stringstream ss(line);
    while (std::getline(ss, cell, ',')) out.push_back(cell);
    if (!line.empty() && line.back() == ',') out.push_back("");
    return out;
}

int main(int argc, char** argv) {
    std::istream* in = &std::cin;
    std::ifstream file;
    if (argc == 2) {
        file.open(argv[1]);
        if (!file) {
            std::cerr << "colstat: cannot open " << argv[1] << "\n";
            return 1;
        }
        in = &file;
    } else if (argc > 2) {
        std::cerr << "usage: colstat [file.csv]\n";
        return 2;
    }

    std::string line;
    if (!std::getline(*in, line)) {
        std::cerr << "colstat: empty input\n";
        return 1;
    }
    const std::vector<std::string> headers = splitCsv(line);
    const size_t n = headers.size();
    std::vector<std::vector<double>> values(n);
    std::vector<bool> numeric(n, true);

    while (std::getline(*in, line)) {
        if (line.empty()) continue;
        const std::vector<std::string> cells = splitCsv(line);
        for (size_t i = 0; i < n && i < cells.size(); ++i) {
            if (cells[i].empty()) continue;
            char* end = nullptr;
            const double v = std::strtod(cells[i].c_str(), &end);
            if (end == cells[i].c_str() || *end != '\0') numeric[i] = false;
            else values[i].push_back(v);
        }
    }

    for (size_t i = 0; i < n; ++i) {
        if (!numeric[i] || values[i].empty()) continue;
        double mn = values[i][0], mx = values[i][0], sum = 0;
        for (const double v : values[i]) {
            if (v < mn) mn = v;
            if (v > mx) mx = v;
            sum += v;
        }
        std::printf("%s\t%zu\t%g\t%g\t%g\n", headers[i].c_str(),
                    values[i].size(), mn, mx, sum / values[i].size());
    }
    return 0;
}
