// Консольная утилита: JSON stdin {"numbers":[...]} → stdout {"sum":int} (лаб. п.3–4).
package main

import (
	"encoding/json"
	"log"
	"os"
)

type input struct {
	Numbers []int `json:"numbers"`
}

type output struct {
	Sum int `json:"sum"`
}

func main() {
	log.SetOutput(os.Stderr)
	var in input
	if err := json.NewDecoder(os.Stdin).Decode(&in); err != nil {
		log.Printf("json decode: %v", err)
		os.Exit(1)
	}
	sum := 0
	for _, n := range in.Numbers {
		sum += n * n
	}
	if err := json.NewEncoder(os.Stdout).Encode(output{Sum: sum}); err != nil {
		log.Printf("json encode: %v", err)
		os.Exit(2)
	}
}
