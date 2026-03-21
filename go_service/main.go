// HTTP-микросервис: POST /compute {"n":int} → {"result":int} (лаб. п.1: тяжёлые вычисления).
// Очередь заданий и воркеры-горутины (лаб. п.2: фоновая обработка).
package main

import (
	"encoding/json"
	"log"
	"net/http"
	"os"
	"sync"
)

const maxN = 1_000_000

type job struct {
	n      int
	result chan int64
}

var (
	jobQueue     chan job
	startWorkers sync.Once
)

// sumSquares1toN = n(n+1)(2n+1)/6
func sumSquares1toN(n int) int64 {
	nf := int64(n)
	return nf * (nf + 1) * (2*nf + 1) / 6
}

func ensureWorkers(n int) {
	startWorkers.Do(func() {
		if n < 1 {
			n = 1
		}
		jobQueue = make(chan job, 64)
		for i := 0; i < n; i++ {
			go worker()
		}
	})
}

func worker() {
	for j := range jobQueue {
		j.result <- sumSquares1toN(j.n)
	}
}

type computeRequest struct {
	N int `json:"n"`
}

type computeResponse struct {
	Result int64 `json:"result"`
}

func handleCompute(w http.ResponseWriter, r *http.Request) {
	if r.Method != http.MethodPost {
		http.Error(w, "method not allowed", http.StatusMethodNotAllowed)
		return
	}
	var req computeRequest
	if err := json.NewDecoder(r.Body).Decode(&req); err != nil {
		http.Error(w, "invalid json", http.StatusBadRequest)
		return
	}
	if req.N < 0 || req.N > maxN {
		http.Error(w, "n out of range [0,1000000]", http.StatusBadRequest)
		return
	}
	j := job{n: req.N, result: make(chan int64, 1)}
	jobQueue <- j
	res := <-j.result
	w.Header().Set("Content-Type", "application/json")
	_ = json.NewEncoder(w).Encode(computeResponse{Result: res})
}

func main() {
	ensureWorkers(4)
	http.HandleFunc("/compute", handleCompute)
	http.HandleFunc("/health", func(w http.ResponseWriter, _ *http.Request) {
		w.WriteHeader(http.StatusOK)
		_, _ = w.Write([]byte("ok"))
	})
	port := os.Getenv("HTTP_PORT")
	if port == "" {
		port = "8080"
	}
	log.Printf("http on :%s", port)
	log.Fatal(http.ListenAndServe(":"+port, nil))
}
