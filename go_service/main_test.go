package main

import (
	"bytes"
	"encoding/json"
	"net/http"
	"net/http/httptest"
	"testing"
)

func TestHandleCompute(t *testing.T) {
	ensureWorkers(2)
	body := bytes.NewBufferString(`{"n":5}`)
	req := httptest.NewRequest(http.MethodPost, "/compute", body)
	rec := httptest.NewRecorder()
	handleCompute(rec, req)
	if rec.Code != http.StatusOK {
		t.Fatalf("code=%d body=%s", rec.Code, rec.Body.String())
	}
	var out computeResponse
	if err := json.Unmarshal(rec.Body.Bytes(), &out); err != nil {
		t.Fatal(err)
	}
	// 1+4+9+16+25 = 55
	if out.Result != 55 {
		t.Fatalf("result=%d want 55", out.Result)
	}
}

func TestHandleComputeBadMethod(t *testing.T) {
	ensureWorkers(1)
	req := httptest.NewRequest(http.MethodGet, "/compute", nil)
	rec := httptest.NewRecorder()
	handleCompute(rec, req)
	if rec.Code != http.StatusMethodNotAllowed {
		t.Fatalf("code=%d", rec.Code)
	}
}
